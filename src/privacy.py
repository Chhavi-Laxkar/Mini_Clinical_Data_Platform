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

    patient_ids = shifted_data[patient_column]

    shift_mapping = {}

    for patient_id in patient_ids.dropna().unique():

        hash_value = hmac.new(
            secret_key.encode(),
            str(patient_id).encode(),
            hashlib.sha256
        ).hexdigest()

        shift_mapping[patient_id] = (
            int(hash_value[:8], 16) % 731
        ) - 365

    shift_days = patient_ids.map(shift_mapping)

    time_shift = pd.to_timedelta(shift_days, unit="D")

    for column in date_columns:

        if column in shifted_data.columns:

            shifted_data[column] = (
                shifted_data[column] + time_shift
            )

    return shifted_data