import pandas as pd


def get_aggregate_summary(file_path, minimum_count=10):

    summary = pd.read_csv(file_path)

    if not {"Metric", "Count"}.issubset(summary.columns):
        raise ValueError("Invalid research summary format!")

    summary["Count"] = pd.to_numeric(
        summary["Count"],
        errors="coerce"
    )

    summary["Count"] = summary["Count"].apply(
        lambda value: (
            int(value)
            if pd.notna(value) and value >= minimum_count
            else "Suppressed"
        )
    )

    return summary


if __name__ == "__main__":

    result = get_aggregate_summary(
        "outputs/research_summary.csv",
        minimum_count=10
    )

    print("\n--- Privacy-Safe Aggregate Query ---")
    print(result.to_string(index=False))