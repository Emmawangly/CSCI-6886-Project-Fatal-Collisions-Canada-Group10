# Fatal Collisions in Canada, 2012-2021

**CSCI 6886 | Big Data Analytics | Group 10 | Deliverable 2**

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

The shared collision-level Parquet dataset is included in the repository and covers reported fatal and non-fatal injury collisions.

The processed dataset contains:

- 1,096,085 collision records
- 17,031 fatal collisions
- 1,079,054 non-fatal injury collisions
- 10 years of data (2012-2021)
- 6 original variables
- Overall fatal collision percentage: 1.5538%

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
the project. The versions below and in `requirements.txt` describe the recorded experimental environment.

Clone the team repository and enter its root:

    git clone https://github.com/Emmawangly/CSCI-6886-Project-Fatal-Collisions-Canada-Group10.git
    cd CSCI-6886-Project-Fatal-Collisions-Canada-Group10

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
Member 2 macOS environment is provided (review its local configuration before use):

    bash start_member2_jupyter.sh

## Required Input Files

Before running the Spark workflow, ensure that
these files are available:

    data/processed/collisions_2012_2021.parquet
    results/pandas_aggregation_result.csv

Both files are included in the team repository. The shared Parquet was verified against the original Member 2 input during integration. The generated standardized Spark Parquet is not tracked; Notebook 05 recreates it.

The Pandas aggregation reference is used to validate
the Spark results.

## Team Execution Order

Open notebooks from the `notebooks/` directory and select the configured Python kernel. Use a separate local working copy when executing notebooks: some cells write result tables, figures and documentation.

### Route A: Start from the included processed dataset

This route does not require the original annual source files.

| Notebook | Purpose |
|---|---|
| [00_spark_setup_test.ipynb](notebooks/00_spark_setup_test.ipynb) | Verify Spark environment |
| [03_pandas_benchmark.ipynb](notebooks/03_pandas_benchmark.ipynb) | Pandas baseline and statistical analysis |
| [04_spark_data_verification.ipynb](notebooks/04_spark_data_verification.ipynb) | Verify data quality and reference results |
| [05_spark_standardization.ipynb](notebooks/05_spark_standardization.ipynb) | Standardize variables and save Spark dataset |
| [06_spark_analysis.ipynb](notebooks/06_spark_analysis.ipynb) | Perform E1 and E2 statistical analysis |
| [07_performance_benchmark.ipynb](notebooks/07_performance_benchmark.ipynb) | Conduct E3 performance experiments |
| [08_final_project_validation.ipynb](notebooks/08_final_project_validation.ipynb) | Project validation and documentation checks |

Save execution outputs only in the separate working copy and shut down each kernel before starting the next notebook. Notebook 08 also contains documentation-generation checks and historical Member 2 validation logic; review its checks before execution in the integrated repository.

### Route B: Start from original annual NCDB files

Obtain the annual source files separately and place them in `data/raw/` using the exact filenames listed in [Data Documentation](data/README.md#72-reproduction-from-the-original-annual-data).

| Notebook | Purpose |
|---|---|
| [01_pandas_pilot.ipynb](notebooks/01_pandas_pilot.ipynb) | 2019 pilot analysis |
| [02_multi_year_check.ipynb](notebooks/02_multi_year_check.ipynb) | Multi-year preparation and collision-level dataset generation |

After generating the shared processed dataset, follow Route A. Complete raw-to-processed reproduction has not yet been independently verified during team integration. The original annual source files are not included in the repository.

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
significant but weak in magnitude. These are conditional severity proportions, not exposure-adjusted driving risks.

![Annual fatal collision percentage by time of day](figures/spark_time_of_day_by_year.png)

Source tables: [annual results](results/spark_annual_analysis.csv), [pooled conditions](results/spark_condition_pooled.csv), [annual conditions](results/spark_condition_by_year.csv) and [chi-square results](results/spark_chi_square.csv).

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
the dataset size increased. In the aggregation-only benchmark, the PySpark-to-Pandas median runtime ratio decreased from 12.39 at W1 to 2.52 at W10. This does not demonstrate a performance crossover or distributed-cluster scalability.

![PySpark workload scaling](figures/07_spark_scaling.png)

All 80 formal timing runs returned results
matching the verified reference outputs.

Source tables: [aggregation timing](results/benchmark_summary.csv), [framework comparison](results/benchmark_comparison.csv), [pipeline timing](results/benchmark_pipeline_summary.csv), [pipeline comparison](results/benchmark_pipeline_comparison.csv) and [memory results](results/benchmark_memory.csv).

## Team Integration Validation

The integration audit compared the submitted result tables and independently checked numerical calculations. The shared processed input matched the original experimental input, and the original results and reproduction archive were preserved.

| Validation category | Checks passed |
|---|---:|
| Pooled Pandas/PySpark comparisons (22 condition categories) | 88/88 |
| Annual summaries and condition groups | 1,360/1,360 |
| Wilson bounds and chi-square/statistical metrics | 516/516 |
| Performance result consistency | 184/184 |
| Total | 2,148/2,148 |

The audit checked stored results and independent validation calculations; it did not rerun the formal benchmarks or all notebooks in the integrated repository. Separate lightweight runtime tests confirmed that Pandas and PySpark could read the shared dataset.

## Project Structure

    Fatal-Collisions-Canada/
        data/
        notebooks/
        src/
        results/
        figures/
        docs/
        report/
        reproduction/        # Separate reproduction evidence
        requirements.txt    # Core pinned dependencies
        requirements-member2.txt  # Recorded Member 2 environment
        start_member2_jupyter.sh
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
Research analysis, raw-data preparation, multi-year collision-level dataset construction, Pandas implementation and statistical interpretation.

Member 2:
Spark implementation, data verification,
standardization, cross-framework validation,
performance evaluation and repository preparation.

Detailed Member 2 records: [contributions](docs/member2_contribution.md) and [environment](docs/member2_environment.txt). The team Implementation and Evaluation Report provides the detailed individual contributions.

## AI Assistance Disclosure

Both members used OpenAI ChatGPT for coding assistance, debugging, data-cleaning guidance, statistical analysis, interpretation, troubleshooting and documentation editing, including identifying inconsistencies between code outputs and reported results. The team members remain responsible for the final implementation, analysis, interpretation and submitted work. See [Member 2 AI disclosure](docs/member2_ai_disclosure.md) and the team report for further details.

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

## Implementation and Evaluation Report

The `report/` directory currently contains the [Member 1 report](report/Member1_Report_Revised.docx) and [Member 2 technical report](report/m2_technical.docx). The [final combined submission report](report/Group10_Implementation_Report_Submission.docx) is available in this repository.
