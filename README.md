# Support Triage Agent

## Project Overview
A Python-based simulated customer support triage system that evaluates fictional support requests using predefined practice rules.

The project uses CSV data and read-only operations. It does not connect to real customer accounts or modify production records.

## Project Structure

- `main.py` – Main Python program.
- `tool-contract.md` – Tool definitions, rules and restrictions.
- `working_data/` – Input practice dataset.
- `output/` – Validation and execution results.

## Tools Implemented

1. **load_cases()** – Loads the practice dataset from the CSV file.
2. **validate_case()** – Checks whether all required input fields are present and valid.
3. **evaluate_request()** – Evaluates support requests using predefined practice rules.
4. **lookup_case()** – Retrieves a fictional support case using its case ID.

## Decision Rules

| Requested Action | Decision |
|---|---|
| Read ticket | Allow read |
| Change plan | Require approval |
| Delete account | Deny |
| Unrecognised action | Review required |

## Execution Steps

1. Open the project folder in VS Code.
2. Ensure Python is installed.
3. Open the terminal.
4. Run:

```bash
python main.py
```

5. View the dataset loading, validation and decision results in the terminal.

## Validation Results

The practice dataset contains 24 records. All 24 records passed the required-field validation test.

## Assumptions

- The dataset contains fictional support cases.
- Input fields are preserved as supplied.
- Decisions follow the documented practice rules.
- Unrecognised actions require further review.

## Limitations

- No real customer accounts are accessed.
- Account changes are not executed.
- Human approval is not performed by the system.
- Decisions are limited to the supplied practice rules.
- The system does not connect to external support platforms.

## Safety

This project is a simulated, read-only support triage system. Original input data is not intentionally modified.
