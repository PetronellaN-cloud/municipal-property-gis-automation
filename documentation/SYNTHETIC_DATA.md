# Synthetic Dataset — Project 001

## Purpose

A demonstration dataset for testing municipal spatial extraction, cleaning, duplicate detection, missing identifiers and automated reporting without publishing operational property records.

## Inputs

The synthetic property shapefile contains 100 generated polygon features with fictional property references (SYN-prefixed identifiers) and deliberate quality issues. The polygons are illustrative, not authoritative cadastral parcels.

| Municipality | Features |
|---|---:|
| City of Johannesburg | 35 |
| City of Tshwane | 20 |
| Ekurhuleni | 40 |
| Midvaal | 5 |
| Total | 100 |

Municipal boundaries: MDB_Local_Municipalities_2026, as supplied in the local test environment. The layer contains 213 features. Its official source URL, licence and redistribution terms must be confirmed before public distribution. If redistribution is not permitted, provide acquisition instructions instead of bundling the boundaries.

## Usage

Keep the .shp, .shx, .dbf, .prj and .cpg files together for each shapefile. Load the boundaries and synthetic properties in ArcGIS Pro. Select the appropriate municipalities and run the V4 batch clipping or Extract Clean and Count Properties tool. Use a separate output directory.

## Publication safeguards

Publish only approved code and synthetic property data. Review source code, workbook metadata, screenshots and reports for internal paths or confidential information. Exclude lock files and unnecessary metadata. The generation script should accompany the dataset after review; exact generation parameters have not been independently verified in this documentation.
## Standalone Synthetic Data Generation — Validated

**Validation date:** 4 December 2026

The synthetic data generator was successfully executed independently of the ArcGIS Pro graphical interface using the ArcGIS Pro Python environment.

### Dataset Configuration

- Total synthetic properties: 100
- Municipalities represented: 4
- Coordinate reference system: EPSG:3857
- Random seed: 42
- Geometry type: Polygon

### Record Classification

| Classification | Record count | LAND_DESCR |
|---|---:|---|
| VALID | 75 | Synthetic Property |
| DUPLICATE | 10 | Synthetic Property |
| UNAPPROVED | 5 | Unapproved Property |
| UNREGISTERED | 5 | Unregistered Property |
| MISSING | 5 | Synthetic Property |
| **Total** | **100** | |

### Attribute Schema Compatibility

The generator automatically creates and populates the following fields:

- `RDSNUMBER`
- `MUNICNAME`
- `TEST_TYPE`
- `RDS_NUMBER`
- `LAND_DESCR`

No manual attribute corrections are required after generation.

### Reproducibility

The corrected synthetic dataset was successfully processed using the V4.0 portfolio toolbox. All seven numerical benchmarks were reproduced, and all six quality assurance reconciliation checks passed.

Exact geometry reproduction requires the same municipal boundary dataset, coordinate reference system and feature ordering.

The municipal boundary dataset is not distributed with the repository pending confirmation of its redistribution permissions.

All generated property polygons and property identifiers are fictional and intended exclusively for software testing, demonstration and portfolio purposes.
