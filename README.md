
# 🗺️ Municipal Property GIS Automation

### Project 001 | Geospatial Automation and Data Science Portfolio

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![ArcGIS Pro](https://img.shields.io/badge/ArcGIS_Pro-2C7AC3?style=for-the-badge&logo=esri&logoColor=white)
![ArcPy](https://img.shields.io/badge/ArcPy-Spatial_Automation-green?style=for-the-badge)
![SQL](https://img.shields.io/badge/SQL-Attribute_Queries-4479A1?style=for-the-badge)
![Version](https://img.shields.io/badge/Development_Version-4.0-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Batch_Processing-Validated-success?style=for-the-badge)
![Data](https://img.shields.io/badge/Data-Synthetic-orange?style=for-the-badge)
![QA](https://img.shields.io/badge/QA_Checks-6%2F6_Passed-brightgreen?style=for-the-badge)

---

## 📌 Project Overview

An automated geospatial data processing and quality assurance system designed to streamline municipal property extraction, spatial clipping, data cleaning, property identification and management reporting.

The solution transforms repetitive manual GIS operations into a reusable ArcGIS Pro Python Toolbox, implementing a spatial Extract, Transform and Load (ETL) workflow.

This project forms part of my Geospatial Automation and Data Science Portfolio.

Version 4.0 has successfully undergone multi-municipality validation using a controlled synthetic property dataset.

---

## 🏆 Project Highlights

| Performance Indicator | Validated Result |
|---|---:|
| Synthetic property records generated | 100 |
| Municipalities tested during batch clipping | 4 |
| Batch clipping processing time | 2.83 seconds |
| Municipalities tested during extraction and cleaning | 3 |
| Property records processed during cleaning | 95 |
| Excluded records | 10 |
| Retained property records | 85 |
| Unique RDS count (sum per municipality) | 70 |
| Additional duplicate records identified | 10 |
| Missing RDS records identified | 5 |
| Record retention rate | 89.47% |
| Extraction, cleaning and reporting time | 9.28 seconds |
| Numerical reconciliation checks passed | 6/6 |
| Failed municipalities | 0 |

**Validation date:** 4 December 2026

These results represent controlled synthetic-data testing and are not production-scale performance benchmarks.

---

## 🎯 Business Problem

Traditional municipal property extraction involves several repetitive GIS operations:

- Selecting municipal boundaries
- Clipping property datasets
- Removing unapproved and unregistered properties
- Identifying duplicate property references
- Investigating missing property identifiers
- Calculating property statistics
- Preparing management reports

These processes can be time-consuming and susceptible to human error.

This project provides an automated, repeatable and scalable approach to spatial data processing and quality assurance.

---

## 🎯 Project Objectives

- Automate municipal property extraction.
- Enable single and batch municipality processing.
- Implement automated property data cleaning.
- Identify duplicate and missing property identifiers.
- Calculate unique property counts.
- Generate automated CSV and Excel reports.
- Improve spatial data quality.
- Reduce repetitive manual GIS processing.
- Validate automation logic using controlled synthetic datasets.

---

## ⚙️ Key Features

- Custom ArcGIS Pro Python Toolbox
- Dynamic municipality selection
- Multiple municipality batch processing
- Automated spatial clipping
- Case-insensitive attribute cleaning
- Unique property identification using RDS numbers
- Duplicate and missing identifier detection
- Automated numerical reconciliation
- CSV quality assurance reports
- Excel management dashboard with charts
- Existing output protection
- Preservation of original source datasets
- Synthetic test data generation
- Reproducible validation workflow

---

## 🔄 Spatial ETL Architecture

```mermaid
flowchart TD
    A[Municipal Boundary Dataset] --> C[Dynamic Municipality Selection]
    B[Property Polygon Dataset] --> D[Spatial Extraction]
    C --> D
    D --> E[Automated Data Cleaning]
    E --> F[Property Identifier Validation]
    F --> G[Unique Property Counting]
    F --> H[Duplicate and Missing ID Detection]
    G --> I[Statistical Reconciliation]
    H --> I
    I --> J[Quality Assurance Checks]
    J --> K[Cleaned Spatial Dataset]
    J --> L[CSV Quality Reports]
    J --> M[Excel Management Dashboard]
```

| ETL Stage | Processing Activity |
|---|---|
| Extract | Municipal selection and spatial clipping |
| Transform | Attribute cleaning, identifier validation and statistical reconciliation |
| Load | Cleaned shapefiles, CSV reports and Excel dashboards |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Automation and business logic |
| ArcPy | Spatial data processing |
| ArcGIS Pro | GIS environment and toolbox execution |
| SQL | Attribute filtering and queries |
| OpenPyXL | Excel reporting and visualisation |
| Pathlib | Portable file and directory management |
| GitHub | Version control and documentation |
| Mermaid | Workflow architecture visualisation |

---

## 📥 Input Requirements

- Municipal boundary dataset
- Property polygon dataset
- Municipality name field
- Property reference identifier field
- Land description field
- Valid spatial reference information
- Output workspace

### Required Fields

| Dataset | Field | Description |
|---|---|---|
| Municipal boundaries | MUNICINAME | Municipality name |
| Property dataset | RDS_NUMBER | Property reference identifier |
| Property dataset | LAND_DESCR | Land description |

The synthetic dataset also contains RDSNUMBER, MUNICINAME and TEST_TYPE fields to support controlled testing.

---

## 🧪 Synthetic Data Engineering

A controlled synthetic property dataset was generated using Python and ArcPy to validate the automation without exposing confidential operational property information.

The dataset contains fictional property identifiers and randomly generated polygon geometries located within selected municipal boundaries.

A fixed random seed of 42 supports repeatable data generation under equivalent processing conditions.

### Synthetic Dataset Configuration

| Municipality | Unique IDs | Extra Duplicates | Unapproved | Unregistered | Missing IDs | Total |
|---|---:|---:|---:|---:|---:|---:|
| City of Johannesburg | 25 | 3 | 2 | 2 | 3 | 35 |
| City of Tshwane | 15 | 3 | 1 | 1 | 0 | 20 |
| Ekurhuleni | 30 | 4 | 2 | 2 | 2 | 40 |
| Midvaal | 5 | 0 | 0 | 0 | 0 | 5 |
| **Total** | **75** | **10** | **5** | **5** | **5** | **100** |

The dataset deliberately includes common property data quality issues to evaluate the reliability of the automated cleaning and validation logic.

Synthetic polygons do not represent actual cadastral properties or legal property boundaries.

---

## 🧹 Automated Data Cleaning

The system applies attribute-based cleaning rules to identify and exclude unapproved and unregistered property records.

### Duplicate Property Identifiers

Duplicate identifiers are reported without automatically deleting their associated geometries.

This preserves potentially valid multiple spatial features associated with a single property reference.

### Missing Property Identifiers

Records with missing identifiers are retained and flagged for further investigation.

### Source Data Protection

The automation is designed to preserve original source datasets by performing processing on generated outputs.

---

## 📊 Multi-Municipality Validation Results

### Batch Spatial Clipping

| Municipality | Expected Features | Actual Features | Status |
|---|---:|---:|---|
| City of Johannesburg | 35 | 35 | PASS |
| City of Tshwane | 20 | 20 | PASS |
| Ekurhuleni | 40 | 40 | PASS |
| Midvaal | 5 | 5 | PASS |
| **Total** | **100** | **100** | **PASS** |

**Processing time:** 2.83 seconds

### Extraction, Cleaning and Property Counting

| Municipality | Original | Excluded | Retained | Unique RDS | Extra Duplicates | Missing |
|---|---:|---:|---:|---:|---:|---:|
| City of Johannesburg | 35 | 4 | 31 | 25 | 3 | 3 |
| City of Tshwane | 20 | 2 | 18 | 15 | 3 | 0 |
| Ekurhuleni | 40 | 4 | 36 | 30 | 4 | 2 |
| **Total** | **95** | **10** | **85** | **70** | **10** | **5** |

**Processing time:** 9.28 seconds

Midvaal was included in the four-municipality batch clipping test but was not selected for the three-municipality extraction and cleaning test.

Unique RDS totals represent the sum of municipality-level distinct identifiers, not a globally distinct identifier count.

---
## Final Technical Validation — V4.0

**Validation date:** 4 December 2026  
**Technical status:** Validated  
**Release status:** Pending publication approval

The Municipal Property GIS Automation toolbox successfully completed end-to-end regression testing using independently generated synthetic property data.

### Validation Results

| Performance indicator | Result |
|---|---:|
| Synthetic properties generated | 100 |
| Municipalities represented | 4 |
| Municipalities included in final cleaning test | 3 |
| Original records processed | 95 |
| Excluded records | 10 |
| Retained records | 85 |
| Unique RDS (sum per municipality) | 70 |
| Extra duplicate records identified | 10 |
| Missing identifiers identified | 5 |
| Retention rate | 89.47% |
| Final processing time | 25.01 seconds |
| Numerical benchmarks matched | 7/7 |
| Quality assurance checks passed | 6/6 |
| QA pass rate | 100% |

### Technical Capabilities

- Automated spatial extraction and clipping.
- Multi-municipality batch processing.
- Rule-based property data cleaning.
- Duplicate and missing identifier detection.
- Automated Excel reporting and management dashboards.
- Data quality reconciliation.
- Standalone synthetic spatial data generation.
- End-to-end regression and reproducibility testing.

### Technical Documentation

- [Data Dictionary](documentation/DATA_DICTIONARY.md)
- [Synthetic Data Documentation](documentation/SYNTHETIC_DATA.md)
- [Validation Report](documentation/VALIDATION_REPORT.md)
- [Synthetic Data Generator](scripts/generate_synthetic_properties.py)
- [Data Sources and Attribution](documentation/DATA_SOURCES.md)
  
### Data Governance and Release Status

All synthetic property polygons and identifiers are fictional and intended for testing and demonstration purposes.

Municipal boundary data redistribution and public release of the portfolio toolbox remain subject to the relevant licensing and source code publication permissions.

The tested workflow has successfully completed technical validation.

## 🛡️ Quality Assurance and Validation

The system incorporates numerical reconciliation to support data integrity.

### Record Reconciliation

```text
Original records = Cleaned records + Excluded records

95 = 85 + 10
```

### Property Identifier Reconciliation

```text
Cleaned records = Unique identifiers
                + Additional duplicate records
                + Missing identifiers

85 = 70 + 10 + 5
```

### Municipality-Level QA Results

| Municipality | Extraction Reconciliation | RDS Reconciliation | Status |
|---|---|---|---|
| City of Johannesburg | PASS | PASS | SUCCESS |
| City of Tshwane | PASS | PASS | SUCCESS |
| Ekurhuleni | PASS | PASS | SUCCESS |

All six numerical reconciliation checks passed.

Automated quality assurance supports, but does not replace, professional review.

---

## 📈 Automated Management Reporting

The V4.0 Excel reporting module generates six worksheets:

| Worksheet | Purpose |
|---|---|
| Dashboard | Management overview and charts |
| Municipal Summary | Municipality-level property statistics |
| Cleaning Statistics | Excluded and retained record statistics |
| Duplicate RDS | Duplicate property identifier reporting |
| Missing RDS | Missing property identifier reporting |
| QA Checks | Numerical reconciliation and validation |

The management dashboard provides property statistics, retention rates, processing statuses and comparative charts.

---

## 📸 Project Demonstration

The following screenshots will be available after the reviewed portfolio files are uploaded.

### Synthetic Property Dataset

![Synthetic Properties](screenshots/01_Synthetic_Properties.png)

### ArcGIS Pro Python Toolbox

![Toolbox Interface](screenshots/02_Toolbox_Interface.png)

### Successful Batch Spatial Clipping

![Batch Clipping](screenshots/03_Batch_Clip_Success.png)

### Automated Extraction, Cleaning and Counting

![Extraction Results](screenshots/04_Extract_Clean_Count_Success.png)

### Management Dashboard

![Management Dashboard](screenshots/05_Management_Dashboard.png)

### Municipal Summary

![Municipal Summary](screenshots/06_Municipal_Summary.png)

### Cleaning Statistics

![Cleaning Statistics](screenshots/07_Cleaning_Statistics.png)

### Duplicate Property Identifiers

![Duplicate RDS](screenshots/08_Duplicate_RDS.png)

### Missing Property Identifiers

![Missing RDS](screenshots/09_Missing_RDS.png)

### Quality Assurance Validation

![QA Validation](screenshots/10_QA_Validation.png)

---

## 📂 Planned Repository Structure

```text
municipal-property-gis-automation/
│
├── documentation/
│   ├── DATA_DICTIONARY.md
│   ├── SYNTHETIC_DATA.md
│   └── VALIDATION_REPORT.md
│
├── municipal_boundaries/
├── synthetic_properties/
├── sample_outputs/
│   ├── Cleaned municipal shapefiles
│   ├── Cleaning_Report.csv
│   ├── RDS_QA.csv
│   └── Municipal_Property_Report.xlsx
│
├── screenshots/
│
├── scripts/
│   ├── generate_synthetic_properties.py
│   ├── prepare_github_package.py
│   └── sanitise_sample_reports.py
│
├── .gitignore
└── README.md
```

The repository is being updated with reviewed synthetic datasets, sample outputs, documentation and supporting scripts.

Municipal boundary redistribution and publication of the main Python Toolbox remain subject to permission and licensing review.

---

## 📤 Expected Outputs

- Municipality-specific clipped property datasets
- Cleaned spatial datasets
- Unique property statistics
- Duplicate identifier reports
- Missing identifier reports
- CSV quality assurance reports
- Excel management dashboard
- Statistical reconciliation results

---

## 🧪 Testing and Validation Status

| Test Scenario | Status |
|---|---|
| Single municipality extraction | Passed |
| Multi-municipality batch clipping | Passed |
| Spatial property clipping | Passed |
| Automated data cleaning | Passed |
| Duplicate identifier detection | Passed |
| Missing identifier detection | Passed |
| Unique property counting | Passed |
| Numerical reconciliation | Passed |
| CSV reporting | Passed |
| Excel management reporting | Passed |
| Controlled synthetic-data validation | Passed |
| Large-scale performance testing | Planned |
| Production deployment validation | Pending |

---

## 📈 Expected Business Benefits

- Reduced repetitive GIS processing
- Improved spatial data consistency
- Standardised municipal property extraction
- Improved property data quality
- Reduced potential for manual errors
- Automated statistical reporting
- Enhanced management visibility
- Improved operational efficiency

Actual business time savings and production-scale performance require separate measurement using authorised operational datasets.

---

## 🚀 Getting Started

### Prerequisites

- ArcGIS Pro
- ArcPy-compatible Python environment
- OpenPyXL
- Municipal boundary dataset
- Property polygon dataset

### Toolbox Usage

Once an authorised toolbox version is available:

1. Clone or download the repository.
2. Open ArcGIS Pro.
3. Navigate to the Catalog pane.
4. Right-click Toolboxes and select Add Toolbox.
5. Select the appropriate Municipal Property Python Toolbox.
6. Open the required property extraction tool.
7. Specify the input datasets, municipalities and output workspace.
8. Execute the tool.
9. Review the generated spatial datasets and quality assurance reports.

### Supporting Preparation Scripts

| Script | Purpose |
|---|---|
| generate_synthetic_properties.py | Generate fictional property test data |
| prepare_github_package.py | Prepare selected spatial files for portfolio packaging |
| sanitise_sample_reports.py | Replace local report paths with portable relative paths |

The preparation scripts support the demonstration workflow and do not replace the main automation toolbox.

---

## 📋 Development History

| Version | Development Milestone |
|---|---|
| V1.0 | Single municipality spatial clipping |
| V2.0 | Batch municipality processing |
| V2.1 | Dynamic parameter improvements |
| V2.2 | Multivalue parameter validation fix |
| V3.0 | Automated cleaning and property quality assurance |
| V4.0 | Excel reporting and management dashboard |
| V4.0 Validation | Controlled multi-municipality synthetic-data testing |

---

## 🚧 Project Status

### Latest Development Version: V4.0

- Single-municipality extraction successfully tested.
- Multi-municipality batch clipping successfully tested.
- Automated data cleaning validated.
- Property counting and identifier validation completed.
- Automated Excel reporting validated.
- All six numerical reconciliation checks passed.
- Portfolio documentation and sample outputs prepared.
- Public release of the main toolbox subject to review.
- Extended production-scale testing planned.

---

## 🔮 Future Enhancements

- Flexible existing output management
- Advanced geometry validation
- Spatial topology checks
- SQL database integration
- PostGIS integration
- Interactive geospatial dashboards
- Performance optimisation
- Advanced spatial analytics
- Automated regression testing
- Historical processing and productivity monitoring

---

## 🔒 Data Privacy and Responsible Development

This portfolio demonstrates geospatial automation, data engineering and software development capabilities.

Property demonstration data is synthetic and does not represent confidential operational property records.

Municipal boundaries are a separate geographic data source and remain subject to applicable licensing and attribution requirements.

Confidential client information, proprietary operational datasets and unauthorised company materials must not be published.

Supporting scripts and reports are prepared using portable file paths where practical.

AI-assisted development tools were used to support implementation, debugging and documentation. Business rules, testing and professional validation remain essential parts of the development process.

---

## 🎓 Skills Demonstrated

- Geospatial data engineering
- Spatial ETL development
- Synthetic data generation
- Python programming
- ArcPy development
- SQL attribute queries
- Object-oriented programming
- GIS process automation
- Software debugging
- Data cleaning and transformation
- Data quality assurance
- Numerical reconciliation
- Automated business intelligence reporting
- Technical documentation
- Version control
- AI-assisted software development

---

## 👩‍💻 Career Development

This project forms part of my professional transition from GIS Specialist to Geospatial Data Scientist.

My focus is on combining GIS, Python, SQL, spatial analytics, data engineering and artificial intelligence to develop practical, reliable and scalable automation solutions.

---

## 👤 Developer

**Petronella Ndlovu**

GIS Specialist | Aspiring Geospatial Data Scientist

[GitHub Profile](https://github.com/PetronellaN-cloud)

---

*Transforming spatial data into intelligent solutions, one project at a time.*
