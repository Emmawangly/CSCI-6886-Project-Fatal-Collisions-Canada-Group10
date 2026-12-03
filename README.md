# Fatal Collisions in Canada, 2012-2021

Big Data Analytics - Deliverable 2

Implementation and Evaluation

## Project Overview

This project investigates fatal collision patterns
in Canada from 2012 to 2021.

It uses Pandas for conventional data analysis and
Apache Spark for big data processing and performance
evaluation.

## Research Questions

- E1: How does the fatal collision percentage change
  across years?

- E2: How is collision severity associated with time
  of day, weather and road surface conditions?

- E3: How does processing performance change as
  the dataset size increases?

## Dataset

Source: Transport Canada, National Collision Database.

The processed dataset contains:

- 1,096,085 collision records
- 17,031 fatal collisions
- 1,079,054 non-fatal injury collisions
- 10 years of data

See [Data Documentation](data/README.md) for the
source, variable definitions and data requirements.

## Experimental Environment

The Member 2 experiments were performed on:

| Component | Configuration |
|---|---|
| Operating system | macOS 27.0.1 |
| Processor | Apple M5 |
| Logical CPU cores | 10 |
| Memory | 32 GiB |
| Python | 3.12.16 |
| Java | OpenJDK 17 |
| Pandas | 2.2.3 |
| PySpark | 4.0.1 |
| Spark master | local[2] |
| Shuffle partitions | 8 |
| Adaptive execution | Disabled |

## Installation

Install Python 3.12 and Java 17 before running
the project.

From the project root, create a Python virtual
environment:

    python3.12 -m venv .venv
    source .venv/bin/activate

Install the required Python packages:

    python -m pip install -r requirements.txt
    python -m pip check

Configure JAVA_HOME to point to your Java 17
installation.

For macOS with Homebrew OpenJDK 17:

    export JAVA_HOME="$(brew --prefix openjdk@17)/libexec/openjdk.jdk/Contents/Home"
    export PATH="$JAVA_HOME/bin:$PATH"

Register the Jupyter kernel:

    python -m ipykernel install --user --name fatal-collisions --display-name "Python (Fatal Collisions)"

Start JupyterLab from the project root:

    python -m jupyterlab

Select the Python (Fatal Collisions) kernel.

An additional startup script for the original
Member 2 macOS environment is provided:

    bash start_member2_jupyter.sh

## Required Input Files

Before running the Spark workflow, ensure that
these files are available:

    data/processed/collisions_2012_2021.parquet
    results/pandas_aggregation_result.csv

The processed Parquet file must be obtained from
the team or regenerated using the final integrated
data preparation workflow.

The Pandas aggregation reference is used to validate
the Spark results.

## Member 2 Execution Order

Open notebooks from the notebooks directory.

Run the notebooks in the following order:

| Notebook | Purpose |
|---|---|
| 00_spark_setup_test.ipynb | Verify Spark environment |
| 04_spark_data_verification.ipynb | Verify data quality and reference results |
| 05_spark_standardization.ipynb | Standardize variables and save Spark dataset |
| 06_spark_analysis.ipynb | Perform E1 and E2 statistical analysis |
| 07_performance_benchmark.ipynb | Conduct E3 performance experiments |
| 08_final_project_validation.ipynb | Validate project files and documentation |

Save each notebook after execution and shut down
its kernel before starting the next notebook.

Member 1's Pandas benchmark notebook is also
retained in the repository:

    notebooks/03_pandas_benchmark.ipynb

The Member 1 research workflow and raw-data preparation process are documented in the project notebooks and supporting documentation.

## Big Data Processing

Spark operations include:

- Reading Parquet data
- Filtering records
- Standardizing categorical variables
- Grouping and aggregation
- Joining summary results
- Saving processed datasets

The Spark annual severity aggregation results
matched the Pandas reference across all 20 groups.

## Key Findings

### E1: Annual Trends

The fatal collision percentage increased in 2020
relative to 2019.

- 2019: 1.5343%
- 2020: 2.0028%
- 2021: 1.9476%

### E2: Collision Conditions

The early morning category had the highest
fatal collision percentage among the four time
categories in every study year.

Pooled fatal collision percentages:

| Time of day | Fatal percentage |
|---|---:|
| Early Morning | 3.7082% |
| Evening | 1.8851% |
| Morning | 1.3381% |
| Afternoon | 1.1884% |

Wilson confidence intervals, chi-square tests
and Cramer's V were calculated.

The observed associations were statistically
significant but weak in magnitude.

## E3: Performance Evaluation

Four workloads were evaluated using one warm-up
run and five measured runs per timing configuration.

### Aggregation-only Benchmark

Median execution time in milliseconds:

| Workload | Records | Pandas | PySpark |
|---|---:|---:|---:|
| W1 | 105,782 | 5.38 | 66.65 |
| W3 | 331,528 | 10.70 | 70.65 |
| W5 | 569,399 | 17.98 | 74.08 |
| W10 | 1,096,085 | 34.76 | 87.60 |

![Aggregation performance](figures/07_runtime.png)

Spark used four cached input partitions for this
benchmark.

### Read-to-Aggregation Benchmark

Median execution time in milliseconds:

| Workload | Pandas | PySpark |
|---|---:|---:|
| W1 | 11.24 | 182.26 |
| W3 | 18.66 | 166.74 |
| W5 | 27.32 | 168.16 |
| W10 | 45.83 | 182.78 |

![Pipeline performance](figures/07_pipeline_runtime.png)

### Memory Evaluation

Sampled peak process-tree RSS includes framework
startup and data processing.

At the largest workload:

- Pandas: 218.11 MiB
- PySpark: 740.75 MiB

![Memory comparison](figures/07_memory.png)

Memory measurements are descriptive and were
performed once per configuration.

## Performance Findings

Pandas was faster across all tested workloads.

However, the relative runtime gap narrowed as
the dataset size increased.

All 80 formal timing runs returned results
matching the verified reference outputs.

## Project Structure

    Fatal-Collisions-Canada/
        data/
        notebooks/
        src/
        results/
        figures/
        docs/
        report/
        requirements.txt
        README.md

## Limitations

- The experiments use one local machine.
- Only four workload sizes were evaluated.
- No distributed cluster was tested.
- No performance crossover point was observed.
- The timing experiments exclude framework startup.
- Read-to-aggregation timing does not include
  original raw-data cleaning and deduplication.
- Memory sampling may miss transient peaks.
- Collision proportions do not measure
  exposure-adjusted driving risk.
- Statistical associations do not establish causality.

## Team Contributions

Member 1:
Research analysis, Pandas implementation and
statistical interpretation.

Member 2:
Spark implementation, data verification,
standardization, cross-framework validation,
performance evaluation and repository preparation.

The detailed individual contributions and AI usage disclosure are provided in Section 7.5 of the Implementation and Evaluation Report.

## Independent-Environment Reproduction

The Member 2 Spark implementation and evaluation were
reproduced in a separate local project workspace with
a newly configured Python environment.

The reproduction verified:

| Verification item | Result |
| --- | ---: |
| Matching dependency versions | 13/13 |
| Collision records retained | 1,096,085 |
| Standardized data values matched | 12,056,935 |
| Data-processing CSV comparisons | 8/8 |
| E1 and E2 CSV comparisons | 6/6 |
| Wilson confidence intervals | 22/22 |
| Chi-square statistics | 4/4 |
| Formal performance evaluations | 88/88 |
| Final validation checks | 53/53 |

The statistical results were reproduced successfully.
Performance measurements were repeated independently
and showed the same overall comparative pattern,
although individual timing and memory measurements
differed.

The original experiment results remain in the main
results and figures directories. Reproduced results
are stored separately to preserve experimental
integrity.

### Reproduction Evidence

- [Reproduction archive](reproduction/README.md)
- [Reproducibility report](reproduction/docs/member2_reproducibility_report.md)
- [Archived results](reproduction/results/)
- [Archived figures](reproduction/figures/)
- [SHA-256 artifact manifest](reproduction/manifest.csv)

The reproduction archive contains 41 original research
artifacts and two additional documentation files.
