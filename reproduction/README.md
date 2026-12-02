# Reproduction Evidence Archive

## 1. Purpose

This directory contains the evidence generated during
the independent-environment reproduction of the Member 2
Spark implementation and performance evaluation.

The reproduction was performed using a separate project
workspace and a newly configured Python environment on
the same local computer.

The original experiment results remain unchanged in the
main project results and figures directories.

## 2. Archive Contents

| Directory | Files | Description |
| --- | ---: | --- |
| docs/ | 1 | Reproducibility report |
| results/ | 35 | Reproduced results and validation evidence |
| figures/ | 5 | Reproduced experimental figures |
| Total | 41 | Original archived research artifacts |

The archive README and manifest are additional
documentation files and are not included in the
41-artifact count.

## 3. Reproduction Results

- All 13 recorded Python dependency versions matched.
- All 1,096,085 collision records were retained.
- All 12,056,935 standardized data values matched.
- Eight data-processing CSV results were reproduced.
- Six E1 and E2 statistical CSV results were reproduced.
- All 22 Wilson confidence intervals were verified.
- All four chi-square statistics and Cramer's V values
  were independently verified.
- All 88 formal performance evaluations were validated.
- All 53 final validation checks passed.

## 4. Original and Reproduced Measurements

The original experimental measurements and the
reproduced measurements are intentionally stored
separately.

Execution time and sampled peak memory are affected by
system load, scheduling, caching and other runtime
conditions. Exact equality is not expected.

Both performance evaluations showed that Pandas was
faster than local PySpark for the tested aggregation
workloads, while the relative execution-time gap
decreased as the workload increased.

These findings are limited to the tested datasets,
operations and local execution environment.

## 5. Statistical Precision

All four chi-square tests were significant at the
0.001 significance level.

The time-of-day p-value experienced numerical underflow
in standard floating-point computation. It should be
reported as p < 0.001 rather than p = 0.

Statistical significance does not establish causation
or a large practical effect.

## 6. Key Evidence

- [Reproducibility report](docs/member2_reproducibility_report.md)
- [Data-processing verification](results/reproduction_04_05_check.csv)
- [Standardized data verification](results/reproduction_processing_check.csv)
- [Statistical reproduction](results/reproduction_06_check.csv)
- [Independent statistical verification](results/reproduction_06_statistics_check.csv)
- [P-value precision audit](results/reproduction_p_value_check.csv)
- [Performance validation](results/reproduction_07_validation.csv)
- [Performance reproduction comparison](results/reproduction_07_comparison.csv)
- [Reproduced aggregation performance](figures/07_runtime.png)
- [Reproduced pipeline performance](figures/07_pipeline_runtime.png)
- [Reproduced memory measurements](figures/07_memory.png)
- [Artifact integrity manifest](manifest.csv)

## 7. Baseline Protection

The original experiment results are available in
the main project [results](../results/) directory.

The original experimental figures are available in
the main project [figures](../figures/) directory.

The original technical reports are available in
the main project [report](../report/) directory.

Archived paths written as results/ or figures/ in the
reproducibility report refer to the reproduction
project root.

## 8. Integrity and Scope

The manifest records the relative path, file size and
SHA-256 checksum of each of the 41 archived artifacts.

The archive does not include the Python virtual
environment, raw datasets, intermediate Parquet
datasets or temporary runtime files.

This archive provides evidence of reproduction in a
separate local environment. It does not establish
reproducibility on a different computer or distributed
cluster.
