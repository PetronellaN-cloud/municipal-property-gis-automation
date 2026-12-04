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
