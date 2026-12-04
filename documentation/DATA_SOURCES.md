# Data Sources and Attribution

## 1. Municipal Boundary Dataset

| Metadata | Description |
|---|---|
| Data custodian | Municipal Demarcation Board (MDB) |
| Country | South Africa |
| Local dataset filename | MDB_Local_Municipalities_2026.shp |
| Data format | ESRI Shapefile |
| Coordinate system used in testing | EPSG:3857 |
| Municipality name field | MUNICNAME |
| Data acquisition | Public download from the MDB website |
| Purpose | Spatial extraction, clipping and synthetic data generation |

### Official Data Sources

- [Municipal Demarcation Board](https://www.demarcation.org.za/)
- [MDB Spatial Knowledge Hub](https://spatialhub-mdb-sa.opendata.arcgis.com/)
- [MDB Spatial Data Portal](https://dataportal-mdb-sa.opendata.arcgis.com/)

### Dataset Preparation

1. Visit the official MDB Spatial Knowledge Hub.
2. Locate the corresponding 2026 local municipal boundary dataset.
3. Review the dataset metadata and applicable terms of use.
4. Download the shapefile.
5. Extract the shapefile and its associated component files.
6. Verify that the municipality name field is MUNICNAME.
7. Ensure the dataset uses EPSG:3857, projecting it if necessary.
8. Store the prepared dataset in the local municipal_boundaries directory.

Exact geometry reproduction requires the same source dataset, geometry, coordinate reference system and feature ordering used during validation.

## 2. Synthetic Property Dataset

The synthetic property dataset was generated using Python and ArcPy for software testing and portfolio demonstration.

- Total records: 100
- Random seed: 42
- Geometry type: Polygon
- Municipalities represented: 4
- Property identifiers: Fictional
- Property geometries: Artificially generated

No operational company property records or client property identifiers are included in the synthetic dataset.

## 3. Data Licensing and Governance

The original municipal boundary dataset is not redistributed through this repository.

Users must obtain the boundary dataset directly from the Municipal Demarcation Board and comply with its applicable terms of use.

All applicable rights in the original municipal boundary data remain with their respective rights holders.

The Municipal Demarcation Board is acknowledged as the source of the municipal boundary information used during project validation.

This project is an independent technical portfolio demonstration and does not imply endorsement by the Municipal Demarcation Board.
