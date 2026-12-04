# Data Dictionary — Project 001

Municipal Property GIS Automation | Version 4.0

## Synthetic property polygons

| Field | Meaning |
|---|---|
| FID | System-generated feature identifier |
| Shape | Polygon geometry |
| Id | Auxiliary identifier; not used as the business key |
| RDSNUMBER | Original synthetic property reference |
| RDS_NUMBER | Property reference required by the V4 cleaning tool |
| MUNICNAME | Municipality assigned during synthetic data generation |
| TEST_TYPE | Intended test category: VALID, DUPLICATE, MISSING, UNAPPROVED or UNREGISTERED |
| LAND_DESCR | Land description required by the V4 cleaning tool |

## Municipal boundaries

| Field | Meaning |
|---|---|
| MUNICNAME | Municipality name used for selection |
| PROVINCE | Province name |
| CAT_B | Municipal code |
| DISTRICT | District code |
| DISTRICT_N | District name |

Both input layers use WGS 1984 Web Mercator (Auxiliary Sphere), EPSG:3857, as observed in ArcGIS Pro. Field widths and complete source schemas have not been independently inspected.

## Output metrics

- Original count: features extracted before cleaning.
- Excluded count: records removed by the unapproved/unregistered rules.
- Cleaned count: retained features, including flagged duplicates and missing references.
- Unique RDS count: distinct nonblank references within each municipality.
- Extra duplicate records: occurrences beyond the first for each repeated reference.
- Missing RDS count: retained records without a reference.
- Retention rate: cleaned count divided by original count.
