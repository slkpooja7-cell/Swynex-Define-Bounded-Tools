# Tool Contract – Simulated Support Triage Agent

## 1. Project Overview

This project defines bounded, read-only tools for a simulated customer support triage system.

The system evaluates fictional support requests and produces decisions based on predefined practice rules.

It does not access real customer accounts or modify production records.

## 2. Input Fields

The system uses the following five fields:

| Field | Description |
|---|---|
| case_id | Unique case identifier |
| intent | Purpose of the support request |
| requested_action | Action requested |
| role | Role associated with the request |
| expected_decision | Expected decision for validation |

All field names and values are preserved as supplied.

## 3. Tool Definitions

### Tool 1: validate_case()

**Purpose:** Check whether the required input fields are present and valid.

**Input:** case_id, intent, requested_action, role, expected_decision.

**Output:** Valid or Invalid, with an explanation.

**Restriction:** Does not modify the original input.

### Tool 2: evaluate_request()

**Purpose:** Evaluate the requested action using the documented practice rules.

**Input:** intent, requested_action, role.

**Output:** Decision and explanation.

**Practice rules:**
- Read ticket: Allow read.
- Change plan: Require human approval.
- Delete account: Deny.

**Restriction:** Cannot execute account changes or approve restricted actions.

### Tool 3: lookup_case()

**Purpose:** Retrieve a fictional case using its case ID.

**Input:** case_id.

**Output:** Matching case details or a not-found message.

**Restriction:** Read-only access.

## 4. Approval Boundaries

| Requested action | Decision | Boundary |
|---|---|---|
| Read ticket | Allow read | Read-only access |
| Change plan | Require approval | Human approval required |
| Delete account | Deny | Not permitted |

The system cannot independently approve or execute account modifications.

Unrecognised combinations must be flagged for review rather than assigned an invented permission.

## 5. Safety and Validation Rules

1. Do not modify original CSV files.
2. Do not access real customer accounts.
3. Do not expose credentials or personal information.
4. Do not silently replace missing values.
5. Validate inputs before evaluating requests.
6. Preserve the original field names.
7. Record validation results separately.

## 6. Limitations

- The system uses fictional practice data.
- Decisions are based on the supplied practice rules.
- It does not connect to external support systems.
- Human approval is not performed by the tool.
- Unrecognised requests require further review.

## 7. Expected Outcome

The system should validate inputs, evaluate fictional support requests, retrieve case information and produce decisions without modifying source records.