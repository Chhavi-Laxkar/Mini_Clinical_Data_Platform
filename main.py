import pandas as pd
import argparse

from src.ingestion import load_data, check_data_quality
from src.privacy import generate_pseudonym, shift_patient_dates
from src.cleaning import (
    remove_duplicates,
    normalize_dates,
    validate_patient_references,
    normalize_drug_names,
    normalize_lab_units,
    validate_required_dates
)

# Configurable Dataset Folder

parser = argparse.ArgumentParser(
    description="Mini Clinical Data Platform"
)

parser.add_argument(
    "--data-folder",
    type=str,
    default="Dataset",
    help="Path to the folder containing clinical CSV files"
)

args = parser.parse_args()

DATA_FOLDER = args.data_folder

patients, conditions, medications, observations = load_data(DATA_FOLDER)

patients, rejected_patients_duplicates = remove_duplicates(
    patients, "Patients"
)

conditions, rejected_conditions_duplicates = remove_duplicates(
    conditions, "Conditions"
)

medications, rejected_medications_duplicates = remove_duplicates(
    medications, "Medications"
)

observations, rejected_observations_duplicates = remove_duplicates(
    observations, "Observations"
)

patients = normalize_dates(patients, ["BIRTHDATE", "DEATHDATE"])
conditions = normalize_dates(conditions, ["START", "STOP"])
medications = normalize_dates(medications, ["START", "STOP"])
observations = normalize_dates(observations, ["DATE"])


# Apply consistent patient-wise date shifting

patients = shift_patient_dates(
    patients, "Id", ["BIRTHDATE", "DEATHDATE"]
)

conditions = shift_patient_dates(
    conditions, "PATIENT", ["START", "STOP"]
)

medications = shift_patient_dates(
    medications, "PATIENT", ["START", "STOP"]
)

observations = shift_patient_dates(
    observations, "PATIENT", ["DATE"]
)

print("\nPatient-wise date shifting completed successfully!")


# Required Date Validation

conditions, rejected_conditions_dates = validate_required_dates(
    conditions, "START", "Conditions"
)

medications, rejected_medications_dates = validate_required_dates(
    medications, "START", "Medications"
)

observations, rejected_observations_dates = validate_required_dates(
    observations, "DATE", "Observations"
)

print("\nCleaning step completed!")


# Patient Reference Validation

conditions, rejected_conditions = validate_patient_references(
    conditions, patients, "Conditions"
)

medications, rejected_medications = validate_patient_references(
    medications, patients, "Medications"
)

observations, rejected_observations = validate_patient_references(
    observations, patients, "Observations"
)

# Combine rejected records audit

import os

os.makedirs("outputs", exist_ok=True)

rejected_records = pd.concat(
    [
        rejected_patients_duplicates,
        rejected_conditions_duplicates,
        rejected_medications_duplicates,
        rejected_observations_duplicates,
        rejected_conditions,
        rejected_medications,
        rejected_observations,
        rejected_conditions_dates,
        rejected_medications_dates,
        rejected_observations_dates
    ],
    ignore_index=True
)

rejected_records.to_csv(
    "outputs/rejected_records_audit.csv",
    index=False
)

print("\nPatient validation completed!")

# Drug Name Normalization
medications = normalize_drug_names(medications)

# Lab Unit Normalization
observations = normalize_lab_units(observations)

# HbA1c Unit Analysis
hba1c_data = observations[
    (observations["CODE"].astype(str) == "4548-4") &
    (observations["UNITS"] == "%")
].copy()


print("\n--- HbA1c Analysis ---")

print("Total HbA1c Records:", len(hba1c_data))

print("\nAvailable Units:")
print(hba1c_data["UNITS"].value_counts(dropna=False))

print("\nSample HbA1c Records:")
print(
    hba1c_data[["DATE", "VALUE", "UNITS"]].head(10)
)

# Metformin Analysis

metformin_data = medications[
    medications["DESCRIPTION"].str.contains(
        "metformin",
        case=False,
        na=False
    )
]

print("\n--- Metformin Analysis ---")

print("Total Metformin Records:", len(metformin_data))

print("\nMetformin Drug Names:")
print(metformin_data["DESCRIPTION"].value_counts().head(10))

print("\nSample Metformin Records:")

print(
    metformin_data[
        ["START", "DESCRIPTION"]
    ].head(10)
)

# Earliest Metformin Start Date

earliest_metformin = (
    metformin_data
    .groupby("PATIENT")["START"]
    .min()
    .reset_index()
)

earliest_metformin.columns = ["PATIENT", "EARLIEST_METFORMIN_START"]

# Merge with patient birth dates

patient_ages = earliest_metformin.merge(
    patients[["Id", "BIRTHDATE"]],
    left_on="PATIENT",
    right_on="Id",
    how="inner"
)

# Calculate age at earliest metformin start

patient_ages["AGE"] = (
    patient_ages["EARLIEST_METFORMIN_START"].dt.year
    - patient_ages["BIRTHDATE"].dt.year
    - (
        (
            patient_ages["EARLIEST_METFORMIN_START"].dt.month
            < patient_ages["BIRTHDATE"].dt.month
        )
        |
        (
            (
                patient_ages["EARLIEST_METFORMIN_START"].dt.month
                == patient_ages["BIRTHDATE"].dt.month
            )
            &
            (
                patient_ages["EARLIEST_METFORMIN_START"].dt.day
                < patient_ages["BIRTHDATE"].dt.day
            )
        )
    ).astype(int)
)

# Filter adult patients

adult_patients = patient_ages[
    patient_ages["AGE"] >= 18
].copy()

print("\n--- Adult Metformin Analysis ---")
print("Unique Metformin Patients:", len(earliest_metformin))
print("Adult Patients:", len(adult_patients))


# Type 2 Diabetes Identification

diabetes_data = conditions[
    conditions["CODE"] == 44054006
].copy()

diabetes_patients = diabetes_data["PATIENT"].unique()

print("\n--- Type 2 Diabetes Analysis ---")

print("Total Type 2 Diabetes Records:", len(diabetes_data))

print(
    "Unique Type 2 Diabetes Patients:",
    len(diabetes_patients)
)

# Identify adult metformin patients with Type 2 Diabetes

eligible_patients = adult_patients[
    adult_patients["PATIENT"].isin(diabetes_patients)
].copy()

print(
    "Adult Metformin Patients with Type 2 Diabetes:",
    len(eligible_patients)
)

# HbA1c Analysis After Metformin Start

hba1c_records = hba1c_data.copy()

hba1c_records["VALUE"] = pd.to_numeric(
    hba1c_records["VALUE"],
    errors="coerce"
)

# Keep HbA1c values greater than 5.7%

hba1c_records = hba1c_records[
    hba1c_records["VALUE"] > 5.7
].copy()

# Merge with eligible patients

final_analysis = hba1c_records.merge(
    eligible_patients[
        ["PATIENT", "EARLIEST_METFORMIN_START"]
    ],
    on="PATIENT",
    how="inner"
)

# Compare calendar dates

final_analysis["HBА1C_DATE"] = final_analysis["DATE"].dt.date

final_analysis["METFORMIN_DATE"] = (
    final_analysis["EARLIEST_METFORMIN_START"].dt.date
)

# HbA1c must be recorded on a later calendar day

final_analysis = final_analysis[
    final_analysis["HBА1C_DATE"]
    > final_analysis["METFORMIN_DATE"]
].copy()


# Generate Privacy-Safe Patient IDs
final_analysis["PATIENT_PSEUDONYM"] = (
    final_analysis["PATIENT"].apply(generate_pseudonym)
)

print("\nPrivacy Protection Applied Successfully!")


# Count unique qualifying patients
final_patients = final_analysis["PATIENT"].nunique()

print("\n--- Final Research Results ---")

print("HbA1c Records Greater Than 5.7%:", len(hba1c_records))

print("Qualifying HbA1c Records:", len(final_analysis))

print("Final Eligible Patients:", final_patients)

# Save Privacy-Safe Research Summary

research_summary = pd.DataFrame({
    "Metric": [
        "Unique Metformin Patients",
        "Adult Metformin Patients",
        "Type 2 Diabetes Records",
        "Qualifying HbA1c Records",
        "Final Eligible Patients"
    ],

    "Count": [
        len(earliest_metformin),
        len(adult_patients),
        len(diabetes_data),
        len(final_analysis),
        final_patients
    ]
})

research_summary.to_csv(
    "outputs/research_summary.csv",
    index=False
)

print("\nResearch summary saved successfully!")

print("Rejected records audit saved successfully!")

# Generate Privacy-Safe Datasets

private_patients = patients.copy()
private_conditions = conditions.copy()
private_medications = medications.copy()
private_observations = observations.copy()

# Replace Patient IDs

private_patients["Id"] = (
    private_patients["Id"].apply(generate_pseudonym)
)

# Replace Patient, Encounter and Payer IDs

for dataset in [
    private_conditions,
    private_medications,
    private_observations
]:

    if "PATIENT" in dataset.columns:
        dataset["PATIENT"] = dataset["PATIENT"].apply(
            generate_pseudonym
        )

    if "ENCOUNTER" in dataset.columns:
        dataset["ENCOUNTER"] = dataset["ENCOUNTER"].apply(
            lambda x: generate_pseudonym("ENCOUNTER_" + str(x))
            if pd.notna(x) else x
        )

    if "PAYER" in dataset.columns:
        dataset["PAYER"] = dataset["PAYER"].apply(
            lambda x: generate_pseudonym("PAYER_" + str(x))
            if pd.notna(x) else x
        )


# Remove direct personal identifiers from patient dataset

sensitive_columns = [
    "SSN", "DRIVERS", "PASSPORT",
    "FIRST", "LAST", "MAIDEN",
    "ADDRESS", "CITY", "STATE",
    "ZIP", "PHONE", "BIRTHPLACE","PREFIX", "SUFFIX", "COUNTY", "LAT", "LON"
]

private_patients.drop(
    columns=sensitive_columns,
    errors="ignore",
    inplace=True
)

# Save privacy-safe datasets

private_patients.to_csv(
    "outputs/private_patients.csv", index=False
)

private_conditions.to_csv(
    "outputs/private_conditions.csv", index=False
)

private_medications.to_csv(
    "outputs/private_medications.csv", index=False
)

private_observations.to_csv(
    "outputs/private_observations.csv", index=False
)

print("\nPrivacy-safe datasets generated successfully!")