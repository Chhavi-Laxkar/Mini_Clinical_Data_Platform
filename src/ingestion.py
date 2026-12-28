import pandas as pd
from pathlib import Path

def load_data(data_folder):

    data_folder = Path(data_folder)

    patients = pd.read_csv(data_folder / "patients.csv")
    conditions = pd.read_csv(data_folder / "conditions.csv")
    medications = pd.read_csv(data_folder / "medications.csv")
    observations = pd.read_csv(data_folder / "observations.csv")

    print("All datasets loaded successfully!")

    print("Patients:", patients.shape)
    print("Conditions:", conditions.shape)
    print("Medications:", medications.shape)
    print("Observations:", observations.shape)

    return patients, conditions, medications, observations

def check_data_quality(data, name):

    print(f"\n--- {name} Data Quality ---")

    print("\nMissing Values:")
    print(data.isnull().sum()[data.isnull().sum() > 0])

    print("\nDuplicate Rows:")
    print(data.duplicated().sum())

    print("\nData Types:")
    print(data.dtypes)


