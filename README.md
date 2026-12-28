# Mini Clinical Data Platform

A privacy-preserving clinical data processing platform developed for Dumroo Hackathon 2026 – Problem 3.

## Project Overview

The Mini Clinical Data Platform processes synthetic clinical datasets to identify patients who meet specific research criteria while protecting sensitive patient information.

The platform integrates patient demographics, medical conditions, medication records, and laboratory observations into a structured data processing pipeline.

It focuses on data quality, clinical research accuracy, privacy protection, and secure aggregate reporting.

## Research Question

**How many patients aged 18 or over when they started metformin, with Type 2 Diabetes, had at least one HbA1c value above 5.7% after their first metformin date?**

## Dataset Information

The project uses four synthetic clinical datasets:

| Dataset | Original Records |
|---|---:|
| Patients | 3,539 |
| Conditions | 35,874 |
| Medications | 371,210 |
| Observations | 1,480,409 |

All datasets are connected using patient identifiers.

## Key Features

### 1. Data Ingestion
- Loads four clinical CSV datasets.
- Supports a configurable dataset folder.
- Checks the availability and quality of input data.

### 2. Data Cleaning and Validation
- Detects and removes duplicate records.
- Normalizes date fields.
- Validates required dates.
- Identifies missing and unknown patient references.
- Normalizes medication names.
- Standardizes laboratory units.

### 3. Privacy Protection
- Replaces patient identifiers with stable pseudonyms.
- Uses HMAC-SHA256 for pseudonym generation.
- Removes direct personal identifiers.
- Pseudonymizes encounter and payer identifiers.
- Applies consistent patient-wise date shifting across datasets.
- Keeps private output datasets separate from public repository files.

### 4. Clinical Research Query

The research query follows these rules:

- Medication must contain Metformin.
- Uses the earliest Metformin START date.
- Patient must be at least 18 years old on that date.
- Type 2 Diabetes is identified using SNOMED code `44054006`.
- HbA1c is identified using LOINC code `4548-4`.
- HbA1c value must be greater than 5.7%.
- HbA1c must be recorded on a later calendar day than the first Metformin date.
- HbA1c unit must be `%`.

### 5. Privacy-Safe Aggregate Reporting
- Generates aggregate research summaries.
- Allows only approved aggregate metrics.
- Suppresses counts below 10.
- Does not expose individual patient records through the aggregate query interface.

## Research Results

The pipeline produced the following results:

| Metric | Count |
|---|---:|
| Unique Metformin Patients | 215 |
| Adult Metformin Patients | 215 |
| Type 2 Diabetes Records | 382 |
| Qualifying HbA1c Records | 658 |
| Final Eligible Patients | **66** |

**Final Research Finding:** 66 unique patients met all the specified research criteria.

## Project Structure

```text
Mini-Clinical-Data-Platform/
│
├── Dataset/
│   ├── patients.csv
│   ├── conditions.csv
│   ├── medications.csv
│   └── observations.csv
│
├── src/
│   ├── ingestion.py
│   ├── cleaning.py
│   ├── privacy.py
│   └── query.py
│
├── tests/
│   └── test_validation.py
│
├── outputs/
│   ├── research_summary.csv
│   └── rejected_records_audit.csv
│
├── main.py
├── README.md
├── DESIGN.md
├── requirements.txt
└── .gitignore
```

Private patient-level CSV outputs are generated locally and excluded from Git tracking.

## Installation

Clone the repository:

```bash
git clone https://github.com/Chhavi-Laxkar/Mini_Clinical_Data_Platform.git
```

Move into the project directory:

```bash
cd Mini_Clinical_Data_Platform
```

Install dependencies:

```bash
py -m pip install -r requirements.txt
```

## Environment Configuration

The platform uses an environment variable for pseudonym generation and consistent date shifting.

In PowerShell:

```powershell
$env:CLINICAL_DATA_SECRET="YourPrivateSecretKey"
```

Keep this secret private. Do not commit it to GitHub.

## Run the Project

Execute the complete pipeline:

```bash
py main.py
```

To use a different dataset folder:

```bash
py main.py --data-folder "path/to/dataset"
```

## Run Tests

Execute the validation test suite:

```bash
py -m unittest discover -s tests -v
```

## Output Files

The pipeline generates:

- `research_summary.csv` – Aggregate research results.
- `rejected_records_audit.csv` – Records rejected during validation and duplicate handling.
- `private_patients.csv` – Privacy-protected patient data.
- `private_conditions.csv` – Privacy-protected condition data.
- `private_medications.csv` – Privacy-protected medication data.
- `private_observations.csv` – Privacy-protected observation data.

Private datasets are excluded from the public repository.

## Technology Stack

- Python
- Pandas
- HMAC and SHA-256
- CSV Data Processing
- Python Unittest

## Privacy and Security Considerations

The platform uses pseudonymization, direct identifier removal, consistent date shifting, and aggregate count suppression.

Aggregate queries are restricted to approved metrics. Counts below 10 are suppressed to reduce disclosure risks.

Repeated or overlapping queries may still create re-identification risks. The current implementation does not provide a complete query-history or differencing-attack prevention mechanism.

## Limitations

- The project uses synthetic clinical datasets.
- Results depend on the quality and completeness of input records.
- Pseudonymization is not equivalent to full anonymization.
- Aggregate suppression alone cannot eliminate all re-identification risks.
- The platform is a research prototype and is not intended for clinical diagnosis or treatment decisions.

## Author

**Chhavi Laxkar**

GitHub: https://github.com/Chhavi-Laxkar

LinkedIn: https://www.linkedin.com/in/chhavi-laxkar-168234411/

## Project

Dumroo Hackathon 2026  
Problem 3 – Mini Clinical Data Platform