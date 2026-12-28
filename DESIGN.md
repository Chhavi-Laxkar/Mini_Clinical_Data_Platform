# Mini Clinical Data Platform
## System Architecture and Technical Design

### 1. Introduction

The Mini Clinical Data Platform is designed to process multiple synthetic clinical datasets and answer a defined medical research question while minimizing exposure of sensitive patient information.

The system follows a modular Python architecture in which ingestion, cleaning, privacy protection, research analysis, and aggregate reporting are handled through separate components.

### 2. System Architecture

The platform follows this processing workflow:

```text
          Four Clinical CSV Datasets
                    |
                    v
              Data Ingestion
                    |
                    v
          Data Quality Assessment
                    |
                    v
          Data Cleaning and Validation
                    |
          ---------------------
          |                   |
          v                   v
     Date Normalization   Duplicate Audit
          |
          v
     Patient-wise Date Shifting
          |
          v
     Patient Reference Validation
          |
          v
     Clinical Data Processing
          |
          v
       Research Query
          |
          v
    Aggregate Research Summary
          |
          v
      Privacy-Safe Outputs
```

### 3. Dataset Integration

Four datasets are processed:

| Dataset | Purpose |
|---|---|
| Patients | Patient demographic information |
| Conditions | Clinical diagnoses |
| Medications | Medication history |
| Observations | Laboratory observations |

Patient references are connected using:

- `patients.Id`
- `conditions.PATIENT`
- `medications.PATIENT`
- `observations.PATIENT`

### 4. Data Cleaning and Validation

The cleaning module handles the following operations:

**Duplicate Detection**

Duplicate records are identified and removed. Removed duplicate records are included in the rejection audit with their dataset name, row number, and rejection reason.

**Date Normalization**

Date fields are converted into a consistent datetime representation. Invalid or missing required dates are rejected and recorded.

**Patient Reference Validation**

Records containing missing or unknown patient references are rejected.

**Medication Normalization**

Medication descriptions are standardized to lowercase and trimmed. Generic medication names are identified.

**Laboratory Unit Normalization**

Laboratory units are standardized. Percentage representations such as `percent` and `percentage` are normalized to `%`.

### 5. Privacy Architecture

Privacy protection is applied through multiple mechanisms.

#### 5.1 Pseudonymization

Patient identifiers are transformed using HMAC-SHA256.

The pseudonym generation process uses a private environment secret.

The same original identifier and secret generate the same pseudonym, supporting consistent joins across datasets.

#### 5.2 Direct Identifier Removal

Direct identifiers such as names, addresses, phone numbers, and government identification fields are removed from privacy-safe patient outputs.

Patient, encounter, and payer identifiers are pseudonymized where present.

#### 5.3 Consistent Date Shifting

Each patient receives a deterministic date-shifting offset.

The same offset is applied to all available date fields belonging to that patient across the four datasets.

This preserves relative date relationships, including:

- Age at medication initiation.
- Medication and observation date comparisons.
- Chronological relationships between clinical records.

### 6. Research Query Logic

The research query identifies patients satisfying all required conditions.

#### Step 1: Identify Metformin Records

Medication descriptions containing Metformin are selected.

#### Step 2: Find First Metformin Date

For every patient, the earliest medication `START` date is calculated.

#### Step 3: Calculate Patient Age

Age is calculated using the patient's birth date and earliest Metformin date.

Only patients aged 18 years or above are retained.

#### Step 4: Identify Type 2 Diabetes

Type 2 Diabetes is identified using SNOMED code:

`44054006`

The diagnosis can occur on any date.

#### Step 5: Identify Qualifying HbA1c Records

HbA1c observations are selected using:

- LOINC code: `4548-4`
- Unit: `%`
- Value: Greater than `5.7`

#### Step 6: Compare Dates

The HbA1c observation must occur on a later calendar day than the patient's first Metformin date.

#### Step 7: Calculate Final Result

Unique patients satisfying all conditions are counted.

### 7. Aggregate Query Interface

The query module provides aggregate research summaries.

It supports:

- Approved aggregate metrics.
- Minimum group-size threshold of 10.
- Suppression of counts below the threshold.
- Rejection of unapproved metric requests.

The interface does not return individual patient-level records.

Repeated or overlapping aggregate queries may still create disclosure risks. Query-history tracking and comprehensive differencing-attack prevention are not implemented in the current version.

### 8. Rejected Records Audit

The system records rejected records and their reasons.

Examples include:

- Duplicate record.
- Missing required date.
- Invalid date.
- Missing patient reference.
- Unknown patient reference.

The audit file contains dataset information, row references, and rejection reasons rather than patient identifiers.

### 9. Output Design

The platform produces two types of output.

**Aggregate Outputs**

- `research_summary.csv`
- `rejected_records_audit.csv`

**Privacy-Safe Dataset Outputs**

- `private_patients.csv`
- `private_conditions.csv`
- `private_medications.csv`
- `private_observations.csv`

Private dataset outputs are excluded from public Git tracking.

### 10. Error Handling and Validation

The project includes unit tests for:

- Missing patient references.
- Unknown patient references.
- Invalid dates.
- Impossible calendar dates.
- Laboratory unit normalization.

The test suite uses Python's built-in `unittest` framework.

### 11. Design Decisions

| Design Decision | Reason |
|---|---|
| Modular Python files | Separation of responsibilities |
| Pandas | Efficient tabular data processing |
| HMAC-SHA256 | Stable keyed pseudonym generation |
| Patient-wise date shifting | Preserve relative clinical timelines |
| Audit CSV | Maintain traceability of rejected records |
| Minimum count suppression | Reduce disclosure from small groups |
| Configurable dataset path | Support reusable input datasets |

### 12. Limitations

- The platform is built using synthetic clinical data.
- Pseudonymization does not guarantee complete anonymity.
- Date shifting preserves relative dates but does not remove every possible privacy risk.
- Small-count suppression does not fully prevent differencing attacks.
- Query-history controls are not implemented.
- The system is a research prototype and not a clinical decision-support tool.

### 13. Future Improvements

Potential future improvements include:

- Query-history monitoring.
- Differencing-attack prevention.
- More comprehensive privacy risk assessment.
- Additional data-quality validation rules.
- Automated pipeline testing.
- Structured API endpoints for aggregate research queries.

### 14. Conclusion

The Mini Clinical Data Platform demonstrates how multiple clinical datasets can be integrated, cleaned, validated, and analyzed while applying privacy-protection mechanisms.

The modular architecture supports reusable processing, transparent rejection auditing, and privacy-conscious aggregate research reporting.