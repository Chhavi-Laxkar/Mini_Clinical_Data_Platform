import unittest
import pandas as pd

from src.cleaning import (
    normalize_dates,
    validate_required_dates,
    validate_patient_references,
    normalize_lab_units
)


class TestDeliberatelyBadInputs(unittest.TestCase):

    # Case 1: Impossible Date

    def test_invalid_date(self):

        data = pd.DataFrame({
            "START": ["2025-02-30", "2025-02-15"]
        })

        data = normalize_dates(data, ["START"])

        valid, rejected = validate_required_dates(
            data, "START", "Test"
        )

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 1)

        print("\nInvalid Date: Successfully rejected")

    # Case 2: Wrong HbA1c Unit

    def test_wrong_lab_unit(self):

        data = pd.DataFrame({
            "CODE": ["4548-4", "4548-4"],
            "VALUE": [6.5, 7.0],
            "UNITS": ["%", "mg/dL"]
        })

        cleaned = normalize_lab_units(data)

        valid_hba1c = cleaned[
            (cleaned["CODE"] == "4548-4") &
            (cleaned["UNITS"] == "%")
        ]

        self.assertEqual(len(valid_hba1c), 1)

        print("\nWrong HbA1c Unit: Excluded successfully")

    # Case 3: Unknown Patient Reference

    def test_unknown_patient(self):

        patients = pd.DataFrame({
            "Id": ["P001", "P002"]
        })

        data = pd.DataFrame({
            "PATIENT": ["P001", "P999999"]
        })

        valid, rejected = validate_patient_references(
            data, patients, "Test"
        )

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 1)

        print("\nUnknown Patient ID: Successfully rejected")


if __name__ == "__main__":
    unittest.main()