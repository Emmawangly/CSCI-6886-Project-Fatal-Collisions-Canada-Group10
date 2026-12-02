# Data Documentation

## 1. Data Source

Dataset: National Collision Database (NCDB)

Publisher: Transport Canada

Official dataset:
https://open.canada.ca/data/en/dataset/1eb9eba7-71d1-4b30-9fb1-30cbdab7e63a

Official data dictionary:
https://open.canada.ca/data/en/dataset/1eb9eba7-71d1-4b30-9fb1-30cbdab7e63a/resource/21eb7966-38da-4814-a80e-521bce6c4c27

Licence: Open Government Licence - Canada, as listed
on the official dataset page.

## 2. Study Period

2012-2021, inclusive.

## 3. Processed Input Dataset

File:

    data/processed/collisions_2012_2021.parquet

The processed dataset was provided by Member 1.

Verified characteristics:

- Records: 1,096,085
- Original variables: 6
- Fatal collisions: 17,031
- Non-fatal injury collisions: 1,079,054
- Overall fatal collision percentage: 1.5538%
- Duplicate collision keys: 0
- Missing collision keys: 0

The collision identifier is based on year and case number.

## 4. Original Variables

| Variable | Description |
|---|---|
| C_YEAR | Collision year |
| C_CASE | Collision case identifier |
| C_SEV | Collision severity |
| C_HOUR | Collision hour |
| C_WTHR | Weather condition |
| C_RSUR | Road surface condition |

## 5. Spark Standardization

Five derived variables were created:

| Variable | Description |
|---|---|
| C_HOUR_INT | Standardized numeric collision hour |
| TIME_OF_DAY | Collision time category |
| IS_FATAL | Binary fatal collision indicator |
| WEATHER_CODE | Standardized weather code |
| ROAD_SURFACE_CODE | Standardized road surface code |

Output:

    data/processed/spark_collisions_standardized.parquet

The standardized dataset contains 1,096,085 rows
and 11 columns.

All original records were retained.

## 6. Missing and Unknown Values

Unknown hours, weather codes and road surface codes
were identified during data quality checks.

Unknown values are retained for quality reporting but
excluded from the corresponding valid-category comparisons.

Valid Other categories are retained in the analysis.

## 7. Data Access and Reproduction

The Member 2 workflow requires the processed input
Parquet file at the path specified above.

Until raw-data preparation is integrated, obtain the
processed input from the project team.

The standardized Spark dataset can be regenerated
using notebooks/05_spark_standardization.ipynb.

The exact annual source inventory and original
record-cleaning and deduplication procedures must
be integrated before claiming full raw-data reproducibility.

## 8. Analytical Limitations

The study includes reported fatal and non-fatal
injury collisions in the processed dataset.

The fatal collision percentage is conditional on
the included collision records.

Traffic exposure and vehicle-kilometres travelled
are not available in the processed dataset.

Observed associations do not establish causality.

