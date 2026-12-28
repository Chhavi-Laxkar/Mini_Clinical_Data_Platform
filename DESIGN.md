# System Design – Mini Clinical Data Platform

## 1. Architecture

The platform follows a modular data processing architecture.

Workflow:

1. Clinical Data Ingestion
2. Data Cleaning
3. Data Validation
4. Data Normalization
5. Clinical Research Analysis
6. Privacy Protection
7. Aggregate Query
8. Output Generation

## 2. Modules

- ingestion.py: Loads four clinical CSV datasets.
- cleaning.py: Handles duplicate removal, date normalization, and data validation.
- privacy.py: Generates stable pseudonymous patient identifiers.
- query.py: Provides privacy-safe aggregate research results.
- main.py: Executes the complete processing workflow.
- test_validation.py: Tests invalid input scenarios.

## 3. Privacy Design

- Patient identifiers are replaced with pseudonymous identifiers where needed.
- Aggregate counts below 10 are suppressed.
- Original datasets are not intended for public sharing.
- Rejected records are maintained with rejection reasons.

## 4. Limitations

- Drug normalization currently focuses on text standardization.
- Laboratory unit normalization does not perform numerical conversion.
- Results depend on the quality of input datasets.
- The platform is a research prototype, not a medical diagnostic system.

## 5. Future Improvements

- Advanced clinical terminology mapping.
- Numerical laboratory unit conversion.
- More automated validation tests.
- Improved aggregate query interface.
- Interactive research dashboard.

## 6. AI Usage Log

AI assistance was used for understanding project requirements, Python code guidance, debugging, documentation, and testing support.

The project was executed and tested in a local development environment.