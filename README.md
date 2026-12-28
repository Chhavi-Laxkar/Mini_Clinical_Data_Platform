# Mini Clinical Data Platform

## 1. Project Overview

The Mini Clinical Data Platform is a Python-based clinical data processing system developed for the Dumroo Hackathon 2026.

The platform processes multiple clinical datasets, performs data cleaning and validation, normalizes selected clinical information, and supports privacy-safe aggregate research queries.

The main objective is to identify eligible adult patients based on medication history, Type 2 Diabetes diagnosis, and HbA1c laboratory results.

This project is developed as a research prototype and is not intended for medical diagnosis or clinical decision-making.

## 2. Problem Statement

Clinical datasets often contain missing values, duplicate records, inconsistent formats, invalid patient references, and sensitive patient information.

This platform addresses these challenges through:

- Clinical data ingestion.
- Data cleaning and validation.
- Duplicate record handling.
- Date and clinical information normalization.
- Rejected-record auditing.
- Patient pseudonymization.
- Privacy-safe aggregate queries.

## 3. Dataset Information

The platform processes four clinical CSV datasets:

1. Patients
2. Conditions
3. Medications
4. Observations

The datasets are stored locally in the `Dataset/` directory.

**Note:** Original clinical datasets are not included in this public repository to protect patient privacy and comply with the hackathon requirements.

## 4. Project Structure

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
├── requirements.txt
├── README.md
├── DESIGN.md
└── .gitignore
```

## 5. Technologies Used

- Python
- Pandas
- CSV Data Processing
- Data Cleaning and Validation
- HMAC-SHA256
- Unit Testing

## 6. Key Features

### Clinical Data Ingestion
Loads four clinical CSV datasets using Python and Pandas.

### Data Cleaning
Handles duplicate records, missing values, date normalization, patient reference validation, and clinical text standardization.

### Data Validation
Checks invalid dates, missing patient identifiers, and unknown patient references.

### Rejected Records Audit
Maintains an audit output containing rejected records and their rejection reasons.

### Privacy Protection
Uses HMAC-SHA256 to generate stable pseudonymous patient identifiers.

### Aggregate Query System
Provides aggregate research summaries and suppresses counts below the configured minimum threshold of 10.

## 7. Research Question

Identify distinct patients who satisfy all the following conditions:

1. Are at least 18 years old at their earliest recorded Metformin start date.
2. Have a Type 2 Diabetes diagnosis with SNOMED code `44054006`.
3. Have an HbA1c observation with LOINC code `4548-4` and a value greater than 5.7%.
4. The qualifying HbA1c observation must occur on a later calendar day than the earliest Metformin start date.

## 8. Preliminary Research Results

The current execution produced the following aggregate results:

| Metric | Count |
|---|---:|
| Unique Metformin Patients | 215 |
| Adult Metformin Patients | 215 |
| Type 2 Diabetes Records | 382 |
| Qualifying HbA1c Records | 658 |
| Final Eligible Patients | 66 |

These are preliminary results based on the current implementation and input datasets.

## 9. Installation and Execution

### Step 1: Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### Step 2: Configure Privacy Secret

In PowerShell, set the environment variable:

```powershell
$env:CLINICAL_DATA_SECRET="YOUR_PRIVATE_SECRET"
```

Use your own private secret. Do not upload it to GitHub.

### Step 3: Run the Main Application

```bash
py main.py
```

### Step 4: Run Aggregate Queries

```bash
py src/query.py
```

### Step 5: Run Validation Tests

```bash
py -m unittest discover -s tests -v
```

## 10. Output Files

The platform generates:

- `research_summary.csv` – Aggregate research results.
- `rejected_records_audit.csv` – Rejected-record audit information and reasons.

## 11. Privacy and Security

- Patient identifiers are pseudonymized using HMAC-SHA256.
- Aggregate counts below 10 are suppressed.
- Original clinical datasets should not be publicly shared.
- Patient-level information should not be included in public output files.
- Privacy secrets must be stored securely and excluded from version control.

**Note:** Pseudonymization is not the same as complete anonymization.

## 12. Limitations

- Drug normalization currently focuses on text standardization.
- Laboratory unit normalization does not perform all numerical unit conversions.
- Results depend on the quality and consistency of the input datasets.
- The current platform is a research prototype.

## 13. Future Improvements

- Advanced clinical terminology mapping.
- More comprehensive laboratory unit conversion.
- Additional automated validation tests.
- Configurable dataset input paths.
- Interactive research dashboard.
- Improved aggregate query interface.

## 14. Design Documentation

Refer to `DESIGN.md` for system architecture, module descriptions, privacy design, limitations, future improvements, and the AI usage log.

## 15. AI Usage Disclosure

AI assistance was used for understanding requirements, Python implementation guidance, debugging, documentation, and testing support.

The project was executed and tested locally.

## 16. Disclaimer

This platform is developed strictly for educational and research purposes. It is not a medical diagnostic tool and must not be used for patient treatment decisions.