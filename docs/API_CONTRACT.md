# SIH26092 NLP API Contract

## Purpose

The NLP system converts natural-language entrepreneur descriptions
into a structured entrepreneur profile.

## Input

Natural-language text.

Example:

"I am a 25 year old woman from rural UP and want to start a tailoring business."

## Output

```json
{
  "age": 25,
  "gender": "female",
  "state": "Uttar Pradesh",
  "district": null,
  "location_type": "rural",
  "social_category": null,
  "minority_status": null,
  "disability_status": null,
  "annual_income": null,
  "employment_status": null,
  "education": null,
  "occupation": null,
  "business_type": "tailoring",
  "business_stage": "new",
  "business_location": null,
  "investment_required": null,
  "loan_required": null,
  "subsidy_required": null,
  "land_ownership": null
}