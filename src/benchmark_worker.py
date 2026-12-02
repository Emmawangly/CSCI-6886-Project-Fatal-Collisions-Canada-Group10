
import argparse
import json
import time

from benchmark import (
    pandas_aggregation,
    spark_aggregation
)

parser = argparse.ArgumentParser()

parser.add_argument("framework")
parser.add_argument("data_path")
parser.add_argument("start_year", type=int)
parser.add_argument("end_year", type=int)
parser.add_argument("mode")

args = parser.parse_args()

spark = None

try:

    if args.framework == "Pandas":

        import pandas as pd

        def execute():

            dataset = pd.read_parquet(
                args.data_path,
                columns=["C_YEAR", "C_SEV"],
                filters=[
                    ("C_YEAR", ">=", args.start_year),
                    ("C_YEAR", "<=", args.end_year)
                ]
            )

            return pandas_aggregation(dataset)

    elif args.framework == "PySpark":

        from pyspark.sql import SparkSession
        from pyspark.sql import functions as F

        spark = (
            SparkSession.builder
            .appName("Read to Aggregation Benchmark")
            .master("local[2]")
            .config(
                "spark.sql.shuffle.partitions", "8"
            )
            .config(
                "spark.sql.adaptive.enabled", "false"
            )
            .getOrCreate()
        )

        spark.sparkContext.setLogLevel("ERROR")

        def execute():

            dataset = (
                spark.read.parquet(args.data_path)
                .select("C_YEAR", "C_SEV")
                .filter(
                    F.col("C_YEAR").between(
                        args.start_year,
                        args.end_year
                    )
                )
            )

            return spark_aggregation(dataset)

    else:

        raise ValueError("Unknown framework")

    records = []

    repetitions = (
        6 if args.mode == "runtime" else 1
    )

    for run_id in range(repetitions):

        start = time.perf_counter()

        output = execute()

        elapsed = time.perf_counter() - start

        records.append({
            "run_id": run_id,
            "phase": (
                "warmup"
                if args.mode == "runtime"
                and run_id == 0
                else "formal"
            ),
            "seconds": elapsed,
            "output": output
        })

finally:

    if spark is not None:
        spark.stop()

print(
    "BENCHMARK_JSON=" + json.dumps(records),
    flush=True
)
