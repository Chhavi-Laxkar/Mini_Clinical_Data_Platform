import hashlib
import hmac
import os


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