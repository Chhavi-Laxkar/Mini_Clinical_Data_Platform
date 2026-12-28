import pandas as pd


def remove_duplicates(data, name):
    duplicate_count = data.duplicated().sum()

    cleaned_data = data.drop_duplicates().copy()

    print(f"\n{name}:")
    print(f"Duplicate rows removed: {duplicate_count}")
    print(f"Remaining rows: {len(cleaned_data)}")

    return cleaned_data


def normalize_dates(data, date_columns):
    cleaned_data = data.copy()

    for column in date_columns:
        if column in cleaned_data.columns:
            cleaned_data[column] = pd.to_datetime(
                cleaned_data[column],
                errors="coerce",
                utc=True,
                format="mixed"
            )

    return cleaned_data 



def validate_patient_references(data, patients, name):

    valid_patient_ids = set(patients["Id"])

    invalid_rows = data[
        data["PATIENT"].isna() |
        ~data["PATIENT"].isin(valid_patient_ids)
    ].copy()

    valid_rows = data.drop(invalid_rows.index).copy()

    rejected = pd.DataFrame({
        "dataset": name,
        "row_number": invalid_rows.index + 2,
        "reason": "Missing or unknown patient reference"
    })

    print(f"\n{name} Patient Validation:")
    print(f"Valid rows: {len(valid_rows)}")
    print(f"Rejected rows: {len(invalid_rows)}")

    return valid_rows, rejected


def normalize_drug_names(data):

    cleaned_data = data.copy()

    if "DESCRIPTION" in cleaned_data.columns:

        cleaned_data["DESCRIPTION"] = (
            cleaned_data["DESCRIPTION"]
            .astype("string")
            .str.strip()
            .str.lower()
        )

        cleaned_data["GENERIC_DRUG"] = cleaned_data["DESCRIPTION"].apply(
            lambda name: "metformin"
            if "metformin" in str(name)
            else name
        )

    print("\nDrug names normalized successfully!")

    return cleaned_data


def normalize_lab_units(data):

    cleaned_data = data.copy()

    if "UNITS" in cleaned_data.columns:
        cleaned_data["UNITS"] = (
            cleaned_data["UNITS"]
            .astype("string")
            .str.strip()
        )

        cleaned_data["UNITS"] = cleaned_data["UNITS"].replace({
            "percent": "%",
            "Percentage": "%"
        })

    print("\nLab units normalized successfully!")

    return cleaned_data


def validate_required_dates(data, date_column, name):

    invalid_rows = data[data[date_column].isna()].copy()

    valid_rows = data.drop(invalid_rows.index).copy()

    rejected = pd.DataFrame({
        "dataset": name,
        "row_number": invalid_rows.index + 2,
        "reason": f"Missing or invalid {date_column}"
    })

    print(f"\n{name} Date Validation:")
    print(f"Valid rows: {len(valid_rows)}")
    print(f"Rejected rows: {len(invalid_rows)}")

    return valid_rows, rejected