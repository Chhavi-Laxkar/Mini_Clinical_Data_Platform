import hashlib
import hmac
import os
import pandas as pd


def generate_pseudonym(patient_id):

    secret_key = os.environ.get("CLINICAL_DATA_SECRET")

    if not secret_key:
        raise ValueError("Privacy secret key is missing!")

    pseudonym = hmac.new(
        secret_key.encode(),
        str(patient_id).encode(),
        hashlib.sha256
    ).hexdigest()

    return "PAT_" + pseudonym[:16]


def shift_patient_dates(data, patient_column, date_columns):

    shifted_data = data.copy()

    secret_key = os.environ.get("CLINICAL_DATA_SECRET")

    if not secret_key:
        raise ValueError("Privacy secret key is missing!")

    for patient_id in shifted_data[patient_column].dropna().unique():

        hash_value = hmac.new(
            secret_key.encode(),
            str(patient_id).encode(),
            hashlib.sha256
        ).hexdigest()

        shift_days = (int(hash_value[:8], 16) % 731) - 365

        patient_mask = shifted_data[patient_column] == patient_id

        for column in date_columns:

            if column in shifted_data.columns:

                shifted_data.loc[patient_mask, column] = (
                    shifted_data.loc[patient_mask, column]
                    + pd.Timedelta(days=shift_days)
                )

    return shifted_data