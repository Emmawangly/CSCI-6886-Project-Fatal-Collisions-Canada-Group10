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

### 7.1 Reproduction from the Processed Dataset

The integrated team repository includes the shared input dataset:

    data/processed/collisions_2012_2021.parquet

This file contains 1,096,085 collision-level records and six original
variables covering 2012-2021. It is intentionally tracked in Git so
that reviewers can reproduce downstream analyses without downloading
the original annual datasets.

After cloning the repository and configuring the documented Python
and Java environment, run the relevant notebooks from the notebooks
directory. Notebook 00 provides a Spark environment check.

The processed-data workflow uses Notebook 03 for the Pandas
baseline, Notebooks 04-06 for Spark verification, standardization
and statistical analysis, Notebook 07 for performance evaluation,
and Notebook 08 for final project validation.

The standardized Spark dataset can be regenerated using Notebook 05:

    data/processed/spark_collisions_standardized.parquet

This generated dataset is intentionally excluded from Git.

### 7.2 Reproduction from the Original Annual Data

The original NCDB annual source files are not included in the
repository. They must be obtained separately from the official
Transport Canada data source listed in Section 1.

Create a local data/raw/ directory and place the required annual
files there using the filenames expected by the Member 1 notebooks.

The source code references the following filename conventions:

| Study period | Expected local filename |
| --- | --- |
| 2012-2018 | y_YEAR_en.xlsx, replacing YEAR with the relevant year |
| 2019 | 2019_dataset_en.xlsx |
| 2020 | y_2020.csv |
| 2021 | y_2021-fr.csv |

Notebook 01 documents the 2019 Pandas pilot workflow.
Notebook 02 documents multi-year data preparation and the
generation of the shared collision-level Parquet dataset.

The raw files, intermediate datasets and generated Spark datasets
are excluded from Git, while the shared processed input is retained.

Before regenerating the shared dataset or rerunning experiments,
use a separate local working copy to preserve the submitted
experimental results.

### 7.3 Scope of Reproducibility

The shared processed dataset was verified against the original
Member 2 experimental input during team integration.

Independent-environment reproduction evidence for the Member 2
workflow is available in the reproduction/ directory.

The raw-data preparation notebooks are included in the integrated
repository. However, complete raw-to-processed reproduction has not
yet been independently verified during this integration because the
original annual source files are not available in this working copy.

Runtime and memory measurements may vary across environments.
Original and reproduced experimental results are retained separately.

## 8. Analytical Limitations

The study includes reported fatal and non-fatal
injury collisions in the processed dataset.

The fatal collision percentage is conditional on
the included collision records.

Traffic exposure and vehicle-kilometres travelled
are not available in the processed dataset.

Observed associations do not establish causality.

