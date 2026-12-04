"""Project 001: generate fictional property polygons using ArcGIS Pro Python.
Run: python generate_synthetic_properties.py --boundaries PATH --output PATH
Defaults resolve relative to the repository, not the user's home directory.
Requires the same municipal geometry and feature ordering for exact reproduction.
"""
import argparse
from pathlib import Path
import random
import arcpy

CONFIG = {
    'Ekurhuleni': (30, 4, 2, 2, 2),
    'City of Johannesburg': (25, 3, 2, 2, 3),
    'City of Tshwane': (15, 3, 1, 1, 0),
    'Midvaal': (5, 0, 0, 0, 0),
}

def generate(boundary_path, output):
    random.seed(42)
    if arcpy.Exists(str(output)) or output.exists():
        raise RuntimeError('Output already exists. Choose a new output path.')
    sr = arcpy.Describe(str(boundary_path)).spatialReference
    if sr.factoryCode != 3857:
        raise ValueError('Use the original EPSG:3857 municipal boundary dataset.')
    boundaries = {}
    with arcpy.da.SearchCursor(str(boundary_path), ['MUNICNAME', 'SHAPE@']) as cursor:
        for name, geom in cursor:
            if name in CONFIG:
                boundaries[name] = boundaries[name].union(geom) if name in boundaries else geom
    for name in CONFIG:
        if name not in boundaries:
            raise RuntimeError('Municipality not found: ' + name)

    def create_polygon(boundary):
        extent = boundary.extent
        for attempt in range(10000):
            x = random.uniform(extent.XMin, extent.XMax)
            y = random.uniform(extent.YMin, extent.YMax)
            size = random.uniform(30, 100)
            points = arcpy.Array([arcpy.Point(x,y), arcpy.Point(x,y+size),
                arcpy.Point(x+size,y+size), arcpy.Point(x+size,y), arcpy.Point(x,y)])
            polygon = arcpy.Polygon(points, sr)
            if boundary.contains(polygon):
                return polygon
        raise RuntimeError('Unable to generate property polygon')


    records = []
    counter = 1

    for name, counts in CONFIG.items():
        unique, duplicates, unapproved, unregistered, missing = counts
        valid_ids = []

        def add(rds, kind):
            land_descr = {
                'UNAPPROVED': 'Unapproved Property',
                'UNREGISTERED': 'Unregistered Property'
            }.get(kind, 'Synthetic Property')

            records.append((
                create_polygon(boundaries[name]),
                rds,
                name,
                kind,
                rds,
                land_descr
            ))

        for i in range(unique):
            rds = f'SYN{counter:06d}'
            counter += 1
            valid_ids.append(rds)
            add(rds, 'VALID')

        for i in range(duplicates):
            add(valid_ids[i], 'DUPLICATE')

        for i in range(unapproved):
            add(f'unapprov_SYN{counter:06d}', 'UNAPPROVED')
            counter += 1

        for i in range(unregistered):
            add(f'unreg_SYN{counter:06d}', 'UNREGISTERED')
            counter += 1

        for i in range(missing):
            add('', 'MISSING')

    print('Records generated:', len(records))
    assert len(records) == 100, f'Expected 100 records, got {len(records)}'

    output.parent.mkdir(parents=True, exist_ok=True)
    with arcpy.EnvManager(overwriteOutput=False):
        arcpy.management.CreateFeatureclass(str(output.parent), output.name, 'POLYGON', spatial_reference=sr)
        fields = [('RDSNUMBER',50), ('MUNICNAME',80), ('TEST_TYPE',30), ('RDS_NUMBER',50), ('LAND_DESCR',80)]
        for name, length in fields:
            arcpy.management.AddField(str(output), name, 'TEXT', field_length=length)
        with arcpy.da.InsertCursor(str(output), ['SHAPE@'] + [f[0] for f in fields]) as cursor:
            for record in records:
                cursor.insertRow(record)
    print('SYNTHETIC DATA GENERATION COMPLETE')
    print('Total properties:', arcpy.management.GetCount(str(output))[0])
    print('Coordinate system:', sr.name)
    print('Output:', output)

if __name__ == '__main__':
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--boundaries', type=Path, default=root / 'municipal_boundaries' / 'MDB_Local_Municipalities_2026.shp')
    parser.add_argument('--output', type=Path, default=root / 'generated_test_data' / 'Synthetic_Properties.shp')
    args = parser.parse_args()
    if args.output.suffix.lower() != '.shp':
        parser.error('--output must end in .shp')
    generate(args.boundaries.resolve(), args.output.resolve())
