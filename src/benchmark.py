
import time


def pandas_aggregation(df):

    result = (
        df.groupby(["C_YEAR", "C_SEV"])
        .size()
        .unstack(fill_value=0)
        .reindex(columns=["1", "2"], fill_value=0)
        .reset_index()
        .sort_values("C_YEAR")
    )

    return tuple(
        tuple(int(value) for value in row)
        for row in result.itertuples(
            index=False,
            name=None
        )
    )


def spark_aggregation(df):

    result = (
        df.groupBy("C_YEAR")
        .pivot("C_SEV", ["1", "2"])
        .count()
        .fillna(0, subset=["1", "2"])
        .orderBy("C_YEAR")
        .collect()
    )

    return tuple(
        (
            int(row["C_YEAR"]),
            int(row["1"]),
            int(row["2"])
        )
        for row in result
    )


def measure_runtime(function, dataset):

    start = time.perf_counter()

    result = function(dataset)

    end = time.perf_counter()

    elapsed = end - start

    return elapsed, result
