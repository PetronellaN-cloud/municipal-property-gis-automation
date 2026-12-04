# Validation Report — Project 001

Version 4.0 | Test date: 4 December 2026

## Batch clipping

100 synthetic features extracted across four municipalities in 2.83 seconds. Four completed, zero skipped and zero failed.

## Extract, clean and count

Three municipalities selected; Midvaal was not included in this run. Processing time: 9.28 seconds.

| Municipality | Original | Excluded | Retained | Unique RDS | Extra duplicates | Missing |
|---|---:|---:|---:|---:|---:|---:|
| City of Johannesburg | 35 | 4 | 31 | 25 | 3 | 3 |
| City of Tshwane | 20 | 2 | 18 | 15 | 3 | 0 |
| Ekurhuleni | 40 | 4 | 36 | 30 | 4 | 2 |
| Total | 95 | 10 | 85 | 70 | 10 | 5 |

Five unapproved and five unregistered records were excluded, with no overlap. Retention rate: 89.47%. Unique RDS totals are summed per municipality, not globally deduplicated.

## Reconciliation

- 95 = 10 excluded + 85 retained.
- 85 = 70 unique references + 10 extra duplicate records + 5 missing references.
- Extraction and RDS reconciliation checks: PASS for all three selected municipalities.
- Excel dashboard, municipal summary, cleaning statistics, duplicate RDS, missing RDS and QA checks were generated.
- Cleaning and RDS QA CSV reports were generated; relative paths were visible in the sanitised cleaning report.

## Issue resolved

The initial cleaning run failed because LAND_DESCR and RDS_NUMBER were absent from the synthetic input. The synthetic schema was updated and the subsequent run succeeded.

## Limitations

Results are based on observed screenshots of a small synthetic test, not an independent rerun or production acceptance test. Timings exclude manual setup and review. Manual baseline and net hours saved have not yet been measured. Boundary-crossing, larger-volume and other untested scenarios require further validation. Publication permissions and hidden metadata remain to be checked.

## Final End-to-End Reproducibility Validation

**Validation date:** 4 December 2026  
**Toolbox version:** V4.0 Portfolio Edition  
**Test environment:** ArcGIS Pro and ArcPy  
**Validation status:** PASSED

### Synthetic Data Generator Improvements

- Standardised the municipality field to `MUNICNAME`.
- Corrected `LAND_DESCR` values for unapproved and unregistered properties.
- Resolved a record-generation assertion error.
- Verified standalone Python execution.
- Successfully generated 100 synthetic property polygons without manual attribute corrections.

### Final Regression Test Results

| Metric | Expected | Actual | Status |
|---|---:|---:|---|
| Original records | 95 | 95 | PASS |
| Excluded records | 10 | 10 | PASS |
| Retained records | 85 | 85 | PASS |
| Unique RDS (sum per municipality) | 70 | 70 | PASS |
| Extra duplicate records | 10 | 10 | PASS |
| Missing identifiers | 5 | 5 | PASS |
| Retention rate | 89.47% | 89.47% | PASS |

### Quality Assurance Results

- Successful municipalities: 3
- Failed municipalities: 0
- Extraction reconciliation: 3/3 PASS
- RDS reconciliation: 3/3 PASS
- Overall QA pass rate: 100%
- Final processing time: 25.01 seconds

### Lessons Learned

The validation process identified attribute schema inconsistencies, incorrect synthetic land descriptions, a record-generation error and an incorrect input dataset selection.

These issues were resolved through systematic debugging, attribute verification and regression testing without modifying the V4 toolbox.

### Conclusion

The tested property extraction, cleaning and reporting workflow successfully reproduced all expected numerical benchmarks using independently generated synthetic property data.

Technical validation is complete for the tested workflow. Public release remains subject to source code publication permission and municipal boundary data licensing.
