import unittest
import pandas as pd

from src.cleaning import (
    validate_patient_references,
    validate_required_dates,
    normalize_dates
)


class TestDataValidation(unittest.TestCase):

    # Test 1: Missing Patient ID

    def test_missing_patient_id(self):

        patients = pd.DataFrame({
            "Id": ["P001", "P002"]
        })

        data = pd.DataFrame({
            "PATIENT": ["P001", None]
        })

        valid, rejected = validate_patient_references(
            data, patients, "Test"
        )

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 1)

    # Test 2: Unknown Patient ID

    def test_unknown_patient_id(self):

        patients = pd.DataFrame({
            "Id": ["P001", "P002"]
        })

        data = pd.DataFrame({
            "PATIENT": ["P001", "P999"]
        })

        valid, rejected = validate_patient_references(
            data, patients, "Test"
        )

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 1)

    # Test 3: Invalid Date

    def test_invalid_date(self):

        data = pd.DataFrame({
            "START": ["2025-01-01", "invalid-date"]
        })

        data = normalize_dates(data, ["START"])

        valid, rejected = validate_required_dates(
            data, "START", "Test"
        )

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 1)


if __name__ == "__main__":
    unittest.main()