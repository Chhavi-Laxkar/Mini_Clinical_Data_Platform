import unittest
import pandas as pd

from src.cleaning import (
    validate_patient_references,
    validate_required_dates,
    normalize_dates,
    normalize_lab_units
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


        # Test 4: Impossible Date

    def test_impossible_date(self):

        data = pd.DataFrame({
            "START": ["2025-02-30", "2025-02-15"]
        })

        data = normalize_dates(data, ["START"])

        valid, rejected = validate_required_dates(
            data, "START", "Test"
        )

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 1)

    # Test 5: Lab Unit Normalization

    def test_lab_unit_normalization(self):

        data = pd.DataFrame({
            "UNITS": [" % ", "percent", "mg/dL"]
        })

        cleaned = normalize_lab_units(data)

        self.assertEqual(cleaned["UNITS"].iloc[0], "%")
        self.assertEqual(cleaned["UNITS"].iloc[1], "%")
        self.assertEqual(cleaned["UNITS"].iloc[2], "mg/dl")
        
 
if __name__ == "__main__":
    unittest.main()