# Member 2 — Reproducibility Report

**Project:** Fatal Collisions in Canada, 2012–2021  
**Course:** Big Data Analytics — Deliverable 2  
**Role:** Spark Implementation and Performance Evaluation  
**Validation date:** December 2, 2026  
**Git baseline:** `1188a3b` (`member2-work`, initial local commit)

## 1. Executive summary

The Member 2 workflow was re-executed in a separate local reproduction workspace using the committed source code, a newly installed Python environment, the Member 1 collision-level input dataset, and the retained Pandas reference results. Notebooks 04–08 completed with no recorded notebook cell errors. The deterministic data-processing and statistical results matched the original results under the validation checks, and the performance experiments were successfully repeated. All 53 final deliverable checks passed.

The standardized dataset retained 1,096,085 collision records and contained 11 columns. All 12,056,935 values in the standardized dataset matched the original standardized dataset in the value-level comparison (data types were not required to be identical). Fourteen deterministic CSV outputs matched their original counterparts under the comparison procedures. The 88 formal performance evaluations produced correct outputs, but the measured runtimes and sampled memory usage varied between runs, as expected for performance measurements. This is evidence of local reproducibility on the same computer, not independent replication on another computer or a full raw-data-to-report reproduction of the entire group project.

## 2. Reproduction setup and scope

| Item | Configuration / result |
| --- | --- |
| Operating environment | macOS, same local computer as original experiments |
| Python | 3.12.16 |
| Pandas | 2.2.3 |
| PySpark | 4.0.1 |
| Java | OpenJDK 17 |
| Spark master | `local[2]` |
| Python dependency verification | 13 of 13 specified package versions matched; `pip check` reported no broken requirements |
| Reproduction input | `data/processed/collisions_2012_2021.parquet` |
| Input integrity | SHA-256 matched the original input; 1,096,085 rows, 6 columns, 2012–2021; zero duplicate collision keys |
| Reference | Retained `results/pandas_aggregation_result.csv` and original baseline results |

The reproduction used an isolated project copy and a separate virtual environment. Original outputs were preserved as comparison baselines before relevant outputs were regenerated. No pre-generated Spark standardized dataset was supplied to the reproduction workspace. The scope starts from the prepared collision-level Parquet input supplied by Member 1; it does not establish independent acquisition or preprocessing of the original NCDB raw files, or re-execution of every Member 1 notebook.

## 3. Notebook execution and deterministic results

| Notebook | Executed non-empty code cells | Recorded cell errors | Result |
| --- | ---: | ---: | --- |
| 04 — Spark data verification | 19 | 0 | PASS |
| 05 — Spark standardization | 12 | 0 | PASS |
| 06 — Spark statistical analysis | 13 | 0 | PASS |
| 07 — Performance benchmark | 28 | 0 | PASS |
| 08 — Final project validation | 14 | 0 | PASS |
| **Total** | **86** | **0** | **PASS** |

Notebook 08 contained 15 code cells, including one empty cell. All 14 non-empty cells executed; the corrected audit found no unexecuted non-empty cells and confirmed source equality with the Git baseline. A preliminary validation assertion had incorrectly assumed that all code cells numbered 14. The audit was corrected to distinguish empty from non-empty cells; no notebook source modification was required. Notebook 05 emitted Py4J and event-loop diagnostics consistent with a shutdown-related issue. Its notebook execution completed, no cell error output was recorded, and its generated results passed the subsequent checks. These diagnostics are not evidence of a failed data transformation, but should not be described as an entirely warning-free run.

### 3.1 Data verification and standardization

- All eight data-verification and standardization CSV comparisons passed.
- The six original fields were preserved across all 1,096,085 records: 6,576,510 original field values were compared.
- The five derived variables (`C_HOUR_INT`, `TIME_OF_DAY`, `IS_FATAL`, `WEATHER_CODE`, `ROAD_SURFACE_CODE`) were regenerated. Comparing all 11 standardized fields across 1,096,085 rows covered 12,056,935 values, with exact value equality after key sorting and with data-type equality disabled.
- The reproduced data contained 17,031 fatal collisions and 1,079,054 non-fatal injury collisions. No duplicate collision keys were detected.

### 3.2 Statistical experiments (E1 and E2)

All six statistical CSV comparisons passed. Independent calculation checks verified the 10 annual counts and fatal-collision proportions, 22 pooled condition categories, 22 Wilson 95% confidence intervals, four chi-square statistics, four Cramer's V values, and expected-frequency checks. The annual time-of-day figure was regenerated and passed the file integrity check.

The separate p-value precision audit confirmed that the three representable p-values matched their recalculated values and that the time-of-day test underflowed to zero in the numerical representation. All four tests were significant at 0.001. The time-of-day result should be reported as `p < 0.001`, not as an exact probability of zero. Statistical significance does not establish causality or a large practical effect.

## 4. Performance reproduction (E3)

The four workloads used the same record counts and year selections as the original experiments: W1 (2019, 105,782 records), W3 (2017–2019, 331,528), W5 (2015–2019, 569,399), and W10 (2012–2021, 1,096,085). Both runtime experiments used one warm-up and five formal runs for each framework/workload configuration. Sampled peak memory used one independent process per configuration, including framework startup, with a requested sampling interval of 10 ms.

| Evaluation | Formal runs | Correct outputs |
| --- | ---: | ---: |
| Aggregation-only runtime | 40 | 40 |
| Read-to-aggregation runtime | 40 | 40 |
| Sampled peak memory | 8 | 8 |
| **Total** | **88** | **88** |

The two runtime experiments each also included eight warm-up runs. Notebook 07 regenerated 10 CSV files and three figures; the fourth performance figure (read-to-aggregation runtime) was regenerated through Notebook 08 and visually checked against the new measurements.

### 4.1 Aggregation-only median runtime (ms)

| Workload | Original Pandas | Original PySpark | Reproduced Pandas | Reproduced PySpark |
| --- | ---: | ---: | ---: | ---: |
| W1 | 5.3788 | 66.6460 | 4.4988 | 97.4561 |
| W3 | 10.7021 | 70.6533 | 13.7121 | 103.2070 |
| W5 | 17.9823 | 74.0829 | 21.8529 | 96.1638 |
| W10 | 34.7599 | 87.6003 | 40.1632 | 111.8212 |

Pandas had lower median runtime in all four workloads in both experiments. The PySpark-to-Pandas median runtime ratio decreased from 12.39 to 2.52 between W1 and W10 in the original experiment, and from 21.66 to 2.78 in the reproduction. The relative runtime gap narrowed as the tested dataset grew, but no performance crossover was observed. These results apply to the tested local configuration and aggregation workload; they do not demonstrate superiority on a distributed cluster or on untested larger datasets.

### 4.2 Read-to-aggregation median runtime (ms)

| Workload | Original Pandas | Original PySpark | Reproduced Pandas | Reproduced PySpark |
| --- | ---: | ---: | ---: | ---: |
| W1 | 11.2377 | 182.2632 | 12.9555 | 271.1554 |
| W3 | 18.6587 | 166.7423 | 20.9183 | 212.3565 |
| W5 | 27.3184 | 168.1568 | 29.5930 | 213.0093 |
| W10 | 45.8266 | 182.7801 | 50.0288 | 224.8825 |

The original and reproduction runs agree on the faster framework for every tested workload. This metric measures the defined read-to-aggregation operation rather than the full cost of setting up a new computing environment. Runtime variability may reflect operating-system scheduling, caches, JVM behavior, or other local conditions; the experiment did not isolate their individual contributions.

### 4.3 Sampled peak process-tree RSS (MiB)

| Workload | Original Pandas | Original PySpark | Reproduced Pandas | Reproduced PySpark |
| --- | ---: | ---: | ---: | ---: |
| W1 | 139.02 | 702.16 | 139.36 | 593.73 |
| W3 | 156.41 | 602.75 | 154.73 | 575.19 |
| W5 | 171.89 | 603.59 | 175.66 | 591.02 |
| W10 | 218.11 | 740.75 | 208.61 | 606.36 |

PySpark used more sampled peak process-tree RSS in every tested configuration in both experiments. The Java process was detected in all Spark memory runs and none of the Pandas runs. Summed process-tree RSS can double-count shared memory, and sampling can miss short-lived peaks. One memory run per configuration is insufficient to estimate run-to-run variation reliably. These values are observed sampled measurements, not exact peak physical-memory consumption.

The reproduction compared 24 performance metrics across aggregation runtime, read-to-aggregation runtime, and sampled peak memory. Exact timing or memory equality was not an acceptance criterion. Original and reproduced measurements should remain separately identifiable rather than replacing the original results in the technical report.

## 5. Final validation and document integrity

| Validation category | Checks | Passed | Failed |
| --- | ---: | ---: | ---: |
| Core deliverable checklist | 41 | 41 | 0 |
| Data-processing validation | 6 | 6 | 0 |
| Documentation checks | 4 | 4 | 0 |
| AI disclosure and contribution checks | 2 | 2 | 0 |
| **Total** | **53** | **53** | **0** |

Nine existing documentation and report files were independently compared with their committed versions and were unchanged. The reproduced pipeline figure was a valid PNG and differed from the original baseline, consistent with regeneration from the newly measured runtime values. Its plotted values were visually reviewed against the reproduction runtime table. The document checks establish file presence and integrity, not independent review of every narrative claim or instructor grading requirement.

## 6. Evidence and limitations

The following evidence files are associated with the local reproduction workspace:

| Evidence path | Purpose |
| --- | --- |
| `results/reproduction_04_05_check.csv` | Eight deterministic processing CSV comparisons |
| `results/reproduction_processing_check.csv` | Data-processing validation evidence |
| `results/reproduction_06_check.csv` | Six statistical CSV comparisons |
| `results/reproduction_06_statistics_check.csv` | Independent statistical calculations |
| `results/reproduction_p_value_check.csv` | p-value precision audit |
| `results/reproduction_07_validation.csv` | Formal performance validation |
| `results/benchmark_comparison.csv` | Reproduced aggregation runtime comparison |
| `results/benchmark_pipeline_comparison.csv` | Reproduced read-to-aggregation runtime comparison |
| `results/benchmark_memory.csv` | Reproduced sampled memory measurements |
| `results/member2_deliverable_check.csv` | Core deliverable checklist |
| `results/spark_processing_validation.csv` | Six final processing checks |
| `results/member2_documentation_check.csv` | Four documentation checks |
| `results/member2_disclosure_check.csv` | Two disclosure and contribution checks |
| `figures/07_pipeline_runtime.png` | Regenerated pipeline performance figure |

These paths refer to the reproduction workspace at the time of validation; identically named benchmark files in the original project or submission copy contain the original measurements. This report summarizes the recorded terminal outputs, tables, and screenshots from the local reproduction; it is not a claim of independent access to or execution on another computer. The input dataset and runtime environment must be prepared separately because the submission repository excludes generated datasets and the virtual environment. Full independent replication and multi-node scalability remain outside the verified scope.

## 7. Conclusion

The Member 2 data-processing, statistical-analysis, performance-evaluation, and final-validation workflows were successfully reproduced from the prepared input dataset in a separate local environment. Deterministic outputs passed the comparison checks, the performance experiments returned correct results and retained their principal comparative conclusions, and all 53 final checks passed. The original technical documentation was preserved. The reproduction evidence supports the reproducibility of the tested Member 2 workflow within the stated scope; team integration and remote GitHub submission are separate delivery steps.
