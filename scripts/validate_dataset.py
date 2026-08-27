import json
from pathlib import Path


# ============================================================
# CONFIGURATION
# ============================================================

DATASET = Path("data/nlp/profile_extraction.jsonl")
ENUMS_FILE = Path("data/processed/enums.json")

REQUIRED_FIELDS = {
    "age",
    "gender",
    "state",
    "district",
    "location_type",
    "social_category",
    "minority_status",
    "disability_status",
    "annual_income",
    "employment_status",
    "education",
    "occupation",
    "business_type",
    "business_stage",
    "business_location",
    "investment_required",
    "loan_required",
    "subsidy_required",
    "land_ownership",
}

BOOLEAN_FIELDS = {
    "disability_status",
    "loan_required",
    "subsidy_required",
    "land_ownership",
}

NUMERIC_FIELDS = {
    "age",
    "annual_income",
    "investment_required",
}

ENUM_FIELDS = {
    "gender",
    "location_type",
    "social_category",
    "minority_status",
    "employment_status",
    "business_stage",
    "business_type",
    "education",
}


# ============================================================
# LOAD CONTROLLED VOCABULARY
# ============================================================

errors = []
warnings = []
examples = []

try:
    with ENUMS_FILE.open("r", encoding="utf-8-sig") as f:
        enums = json.load(f)
except FileNotFoundError:
    print(f"ERROR: Could not find {ENUMS_FILE}")
    raise SystemExit(1)

except json.JSONDecodeError as e:
    print(f"ERROR: Invalid enums.json - {e}")
    raise SystemExit(1)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def is_null(value):
    return value is None


def validate_number(field, value, line_number):
    if value is None:
        return

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        errors.append(
            f"Line {line_number}: {field} must be a number or null"
        )


def validate_boolean(field, value, line_number):
    if value is None:
        return

    if not isinstance(value, bool):
        errors.append(
            f"Line {line_number}: {field} must be true, false, or null"
        )


def validate_enum(field, value, line_number):
    if value is None:
        return

    allowed_values = enums.get(field)

    if allowed_values is None:
        return

    if value not in allowed_values:
        errors.append(
            f"Line {line_number}: Invalid {field}='{value}'. "
            f"Allowed values: {allowed_values}"
        )


# ============================================================
# READ DATASET
# ============================================================

try:
    with DATASET.open("r", encoding="utf-8-sig") as f:

        for line_number, line in enumerate(f, start=1):

            if not line.strip():
                continue

            # ------------------------------------------------
            # JSON VALIDATION
            # ------------------------------------------------

            try:
                item = json.loads(line)

            except json.JSONDecodeError as e:
                errors.append(
                    f"Line {line_number}: Invalid JSON - {e}"
                )
                continue

            # ------------------------------------------------
            # TOP-LEVEL STRUCTURE
            # ------------------------------------------------

            if "id" not in item:
                errors.append(
                    f"Line {line_number}: Missing id"
                )

            if "input" not in item:
                errors.append(
                    f"Line {line_number}: Missing input"
                )
            elif not isinstance(item["input"], str):
                errors.append(
                    f"Line {line_number}: input must be a string"
                )
            elif not item["input"].strip():
                errors.append(
                    f"Line {line_number}: input cannot be empty"
                )

            if "output" not in item:
                errors.append(
                    f"Line {line_number}: Missing output"
                )
                continue

            if not isinstance(item["output"], dict):
                errors.append(
                    f"Line {line_number}: output must be a JSON object"
                )
                continue

            output = item["output"]

            # ------------------------------------------------
            # FIELD VALIDATION
            # ------------------------------------------------

            output_fields = set(output.keys())

            missing = REQUIRED_FIELDS - output_fields
            extra = output_fields - REQUIRED_FIELDS

            if missing:
                errors.append(
                    f"Line {line_number}: Missing fields: "
                    f"{sorted(missing)}"
                )

            if extra:
                errors.append(
                    f"Line {line_number}: Unexpected fields: "
                    f"{sorted(extra)}"
                )

            # ------------------------------------------------
            # TYPE VALIDATION
            # ------------------------------------------------

            for field in NUMERIC_FIELDS:

                if field in output:
                    validate_number(
                        field,
                        output[field],
                        line_number
                    )

            for field in BOOLEAN_FIELDS:

                if field in output:
                    validate_boolean(
                        field,
                        output[field],
                        line_number
                    )

            # ------------------------------------------------
            # ENUM VALIDATION
            # ------------------------------------------------

            for field in ENUM_FIELDS:

                if field in output:
                    validate_enum(
                        field,
                        output[field],
                        line_number
                    )

            # ------------------------------------------------
            # AGE VALIDATION
            # ------------------------------------------------

            age = output.get("age")

            if age is not None:

                if isinstance(age, (int, float)) and not isinstance(age, bool):

                    if age < 0 or age > 120:
                        errors.append(
                            f"Line {line_number}: "
                            f"Unrealistic age: {age}"
                        )

            # ------------------------------------------------
            # INCOME VALIDATION
            # ------------------------------------------------

            income = output.get("annual_income")

            if income is not None:

                if isinstance(income, (int, float)) and not isinstance(income, bool):

                    if income < 0:
                        errors.append(
                            f"Line {line_number}: "
                            f"annual_income cannot be negative"
                        )

            # ------------------------------------------------
            # INVESTMENT VALIDATION
            # ------------------------------------------------

            investment = output.get("investment_required")

            if investment is not None:

                if isinstance(investment, (int, float)) and not isinstance(investment, bool):

                    if investment < 0:
                        errors.append(
                            f"Line {line_number}: "
                            f"investment_required cannot be negative"
                        )

            examples.append(item)

except FileNotFoundError:

    print(f"ERROR: Dataset not found: {DATASET}")
    raise SystemExit(1)


# ============================================================
# DUPLICATE VALIDATION
# ============================================================

ids = [x.get("id") for x in examples]

duplicate_ids = {
    x for x in ids
    if ids.count(x) > 1
}

inputs = [
    x.get("input", "").strip().lower()
    for x in examples
]

duplicate_inputs = {
    x for x in inputs
    if inputs.count(x) > 1
}


if duplicate_ids:

    errors.append(
        f"Duplicate IDs: {sorted(duplicate_ids)}"
    )


if duplicate_inputs:

    errors.append(
        "Duplicate input sentences found"
    )


# ============================================================
# DATASET SUMMARY
# ============================================================

print("=" * 60)
print("SIH26092 NLP DATASET VALIDATION")
print("=" * 60)

print(f"Dataset:           {DATASET}")
print(f"Examples checked:  {len(examples)}")
print(f"Errors found:      {len(errors)}")
print(f"Warnings:          {len(warnings)}")


# ============================================================
# RESULTS
# ============================================================

if errors:

    print("\nERRORS:")

    for error in errors:
        print(f"  ❌ {error}")

    print("\nRESULT: DATASET FAILED")

    raise SystemExit(1)


print("\n✓ JSON format valid")
print("✓ Required fields present")
print("✓ No unexpected fields")
print("✓ Field types valid")
print("✓ Controlled vocabulary valid")
print("✓ Age values valid")
print("✓ Financial values valid")
print("✓ IDs unique")
print("✓ Inputs unique")

print("\nRESULT: DATASET VALID")