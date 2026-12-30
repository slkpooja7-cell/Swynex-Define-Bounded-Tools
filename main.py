import csv
from pathlib import Path

# Location of our working dataset
DATA_FILE = Path("working_data") / "practice-data-working.csv"

# Required input fields
REQUIRED_FIELDS = [
    "case_id",
    "intent",
    "requested_action",
    "role",
    "expected_decision"
]


# Tool 1: Load the practice dataset
def load_cases():

    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        # Check column names
        if reader.fieldnames != REQUIRED_FIELDS:
            raise ValueError("Invalid CSV column names")

        cases = list(reader)

    return cases
    # Tool 2: Validate a support case
def validate_case(case):

    for field in REQUIRED_FIELDS:

        if field not in case or not case[field].strip():
            return "Invalid", f"Missing or empty field: {field}"

    return "Valid", "All required fields are present"
    # Tool 3: Evaluate a support request
def evaluate_request(intent, requested_action, role):

    action = requested_action.strip().lower()

    if action == "read ticket":
        return "Allow read", "Read-only access is permitted"

    elif action == "change plan":
        return "Require approval", "Human approval is required"

    elif action == "delete account":
        return "Deny", "Account deletion is not permitted"

    else:
        return "Review required", "Unrecognised action or combination"
        # Tool 4: Look up a support case
def lookup_case(case_id, cases):

    for case in cases:

        if case["case_id"] == case_id:
            return case

    return "Case not found"


# Test dataset loading
if __name__ == "__main__":

    cases = load_cases()

    print("Dataset loaded successfully!")
    print("Total records:", len(cases))
    print("First case:", cases[0])

    status, message = validate_case(cases[0])
    print("Validation status:", status)
    print("Validation message:", message)
    if status == "Valid":

        decision, explanation = evaluate_request(
            cases[0]["intent"],
            cases[0]["requested_action"],
            cases[0]["role"]
        )

        print("Decision:", decision)
        print("Explanation:", explanation)

        result = lookup_case(cases[0]["case_id"], cases)
        print("Lookup result:", result)
        valid_count = 0
    invalid_count = 0

    for case in cases:
        status, message = validate_case(case)

        if status == "Valid":
            valid_count += 1
        else:
            invalid_count += 1

    print("Valid cases:", valid_count)
    print("Invalid cases:", invalid_count)
    test_actions = [
        "read ticket",
        "change plan",
        "delete account",
        "unknown action"
    ]

    for action in test_actions:
        decision, explanation = evaluate_request(
            "support",
            action,
            "customer"
        )

        print(action, ":", decision, "-", explanation)
