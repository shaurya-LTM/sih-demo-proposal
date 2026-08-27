import json
from pathlib import Path

DATASET = Path("data/nlp/profile_extraction.jsonl")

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
    "land_ownership"
}

errors = []
examples = []

with DATASET.open("r", encoding="utf-8-sig") as f:
    for line_number, line in enumerate(f, start=1):

        if not line.strip():
            continue

        try:
            item = json.loads(line)
        except json.JSONDecodeError as e:
            errors.append(f"Line {line_number}: Invalid JSON - {e}")
            continue

        if "id" not in item:
            errors.append(f"Line {line_number}: Missing id")

        if "input" not in item:
            errors.append(f"Line {line_number}: Missing input")

        if "output" not in item:
            errors.append(f"Line {line_number}: Missing output")
            continue

        output_fields = set(item["output"].keys())

        missing = REQUIRED_FIELDS - output_fields
        extra = output_fields - REQUIRED_FIELDS

        if missing:
            errors.append(
                f"Line {line_number}: Missing fields: {sorted(missing)}"
            )

        if extra:
            errors.append(
                f"Line {line_number}: Unexpected fields: {sorted(extra)}"
            )

        examples.append(item)

ids = [x.get("id") for x in examples]
duplicate_ids = {x for x in ids if ids.count(x) > 1}

inputs = [x.get("input") for x in examples]
duplicate_inputs = {x for x in inputs if inputs.count(x) > 1}

if duplicate_ids:
    errors.append(f"Duplicate IDs: {sorted(duplicate_ids)}")

if duplicate_inputs:
    errors.append("Duplicate input sentences found")

print("=" * 50)
print("SIH26092 NLP DATASET VALIDATION")
print("=" * 50)

print(f"Examples checked: {len(examples)}")
print(f"Errors found:     {len(errors)}")

if errors:
    print("\nERRORS:")
    for error in errors:
        print("  ❌", error)

    print("\nRESULT: FAILED")
    raise SystemExit(1)

print("\n✓ JSON format valid")
print("✓ All required fields present")
print("✓ No unexpected fields")
print("✓ IDs unique")
print("✓ Inputs unique")

print("\nRESULT: DATASET VALID")
