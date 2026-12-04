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

  ## Validated Synthetic Property Schema — V4.0

**Last validated:** 4 December 2026

| Field name | Data type | Length | Description |
|---|---|---:|---|
| FID | Object ID | — | System-generated feature identifier |
| Shape | Geometry | — | Synthetic property polygon |
| Id | Integer | — | System-created identifier field |
| RDSNUMBER | Text | 50 | Original synthetic property identifier |
| MUNICNAME | Text | 80 | Municipality name |
| TEST_TYPE | Text | 30 | Synthetic record classification |
| RDS_NUMBER | Text | 50 | V4-compatible property identifier |
| LAND_DESCR | Text | 80 | Property description used to represent cleaning scenarios |

### TEST_TYPE Classification

| Value | Description |
|---|---|
| VALID | Valid synthetic property record |
| DUPLICATE | Additional record sharing an existing property identifier |
| UNAPPROVED | Synthetic unapproved property |
| UNREGISTERED | Synthetic unregistered property |
| MISSING | Property with a missing RDS identifier |

### LAND_DESCR Values

| Classification | Description |
|---|---|
| VALID | Synthetic Property |
| DUPLICATE | Synthetic Property |
| UNAPPROVED | Unapproved Property |
| UNREGISTERED | Unregistered Property |
| MISSING | Synthetic Property |

### Data Quality Rules

- Unapproved and unregistered properties are excluded during cleaning.
- Duplicate property identifiers are retained and reported.
- Missing property identifiers are retained and flagged.
- Unique RDS counts exclude missing identifiers.
- Dashboard unique RDS totals represent the sum of municipal counts, not globally distinct identifiers.
- Both the municipal boundary dataset and synthetic property dataset use `MUNICNAME`.

### Schema Validation Status

The corrected attribute schema was successfully validated through standalone synthetic data generation and end-to-end V4.0 regression testing.

All seven numerical benchmarks were reproduced, and all six QA reconciliation checks passed.
