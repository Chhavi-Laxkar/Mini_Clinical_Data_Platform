import pandas as pd


MINIMUM_COUNT = 10

# Only approved aggregate metrics are allowed
ALLOWED_METRICS = [
    "Unique Metformin Patients",
    "Adult Metformin Patients",
    "Type 2 Diabetes Records",
    "Qualifying HbA1c Records",
    "Final Eligible Patients"
]


def get_aggregate_summary(file_path, minimum_count=MINIMUM_COUNT):

    if minimum_count < MINIMUM_COUNT:
        raise ValueError("Minimum count cannot be below 10!")

    summary = pd.read_csv(file_path)

    if not {"Metric", "Count"}.issubset(summary.columns):
        raise ValueError("Invalid research summary format!")

    # Allow only approved aggregate metrics
    summary = summary[
        summary["Metric"].isin(ALLOWED_METRICS)
    ].copy()

    summary["Count"] = pd.to_numeric(
        summary["Count"],
        errors="coerce"
    )

    # Suppress counts below 10
    summary["Count"] = summary["Count"].apply(
        lambda value: (
            int(value)
            if pd.notna(value) and value >= minimum_count
            else "Suppressed"
        )
    )

    return summary


def query_aggregate(metric_name, file_path):

    if metric_name not in ALLOWED_METRICS:
        raise ValueError(
            "Query denied: Only approved aggregate queries are allowed."
        )

    summary = get_aggregate_summary(file_path)

    result = summary[
        summary["Metric"] == metric_name
    ]

    if result.empty:
        raise ValueError("Requested metric is not available!")

    return result


if __name__ == "__main__":

    result = get_aggregate_summary(
        "outputs/research_summary.csv"
    )

    print("\n--- Privacy-Safe Aggregate Query ---")
    print(result.to_string(index=False))

    print("\n--- Example Aggregate API Query ---")

    query_result = query_aggregate(
        "Final Eligible Patients",
        "outputs/research_summary.csv"
    )

    print(query_result.to_string(index=False))

    print(
        "\nPrivacy Notice: Repeated or overlapping aggregate queries "
        "may reveal information about individuals. "
        "Only approved aggregate metrics are permitted."
    )