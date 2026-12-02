# Individual Contribution - Member 2

Project: Fatal Collisions in Canada, 2012-2021

Course: Big Data Analytics

Role: Spark Implementation and Performance Evaluation

## B01 - Environment Setup

- Configured Python 3.12 and Java 17.
- Established an isolated Python environment.
- Installed and verified the required packages.
- Configured JupyterLab and PySpark.
- Executed Spark setup and correctness tests.
- Recorded the experimental hardware and software
  environment.

## B02 - Data Verification

- Verified the processed dataset supplied by Member 1.
- Confirmed 1,096,085 collision-level records.
- Checked the six original variables.
- Verified the 2012-2021 study period.
- Checked collision identifiers, duplicate keys,
  null values and unknown category codes.
- Generated data quality reports.

## B03 - Data Standardization

- Standardized collision hour and time categories.
- Created the binary fatal collision indicator.
- Standardized weather and road surface codes.
- Created five derived variables.
- Preserved all original records.
- Saved the standardized Spark Parquet dataset.

## B04 - Spark Data Processing

- Implemented Spark data reading, filtering,
  transformation and aggregation.
- Verified the integrity of the standardized dataset.
- Compared Spark annual severity counts with the
  Pandas reference provided by Member 1.
- Confirmed exact agreement across all 20 groups.

## B05 - Statistical Analysis

- Implemented annual collision analysis using Spark.
- Reproduced pooled condition comparisons.
- Calculated 95 percent Wilson confidence intervals.
- Conducted chi-square tests and calculated Cramer's V.
- Examined rare road surface categories.
- Extended the condition analysis across individual
  study years.
- Generated 220 annual condition-level results.
- Produced the annual time-of-day comparison figure.

## B06 - Benchmark Development

- Developed reusable Pandas and PySpark aggregation
  functions with AI assistance.
- Established a consistent output format.
- Implemented high-resolution runtime measurement.
- Verified the functions using known test data.
- Completed pilot testing on the 2019 dataset.

## B07 - Performance Evaluation

- Evaluated four dataset sizes covering 1, 3, 5
  and 10 years of collision records.
- Completed 40 formal aggregation-only timing runs.
- Completed 40 formal read-to-aggregation timing runs.
- Conducted 16 additional warm-up runs.
- Verified the correctness of all formal outputs.
- Performed eight independent process-tree RSS
  memory measurements.
- Confirmed JVM detection in all Spark memory tests.
- Compared runtime, throughput, variability and
  relative scaling behavior.
- Generated performance summary tables and figures.

## B08 - Documentation and Deliverables

Completed activities:

- Conducted the project file inventory.
- Verified 41 core project deliverables.
- Organized five research figures.
- Recorded Python package dependencies.
- Prepared README and data documentation.
- Prepared Git exclusion rules.
- Prepared the Member 2 technical report with
  AI assistance.
- Prepared the AI usage disclosure and individual
  contribution documentation.

Remaining activities:

- Integrate the final team repository.
- Verify reproduction in a clean environment.
- Complete final code review and demonstration
  preparation with the team.

## Collaboration

Member 1 supplied the processed collision dataset,
Pandas aggregation reference and initial benchmark
materials.

Member 2 used these materials to implement and
validate the Spark workflow and conduct controlled
cross-framework performance experiments.

The division of responsibilities allowed the
Pandas and Spark components to be developed and
compared while maintaining a common dataset and
reference outputs.

## Scope and Limitations

Member 2 worked with the processed dataset
provided by Member 1.

The original raw-data acquisition and initial
deduplication workflow were not independently
reproduced by Member 2 at this stage.

The performance evaluation was conducted on one
local machine and does not demonstrate multi-node
distributed-cluster performance.

The final analytical model and complete raw-data
workflow require integration with Member 1.

## AI Assistance

The implementation, documentation and technical
report were developed with ChatGPT assistance.

See member2_ai_disclosure.md for details.

