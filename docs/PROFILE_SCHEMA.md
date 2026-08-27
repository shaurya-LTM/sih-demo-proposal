# SIH26092 Entrepreneur Profile Schema

This schema defines the structured profile extracted from user input.

## Identity

- age
- gender

## Location

- state
- district
- location_type
- business_location

## Social Eligibility

- social_category
- minority_status
- disability_status

## Financial Information

- annual_income
- investment_required
- loan_required
- subsidy_required

## Employment and Business

- employment_status
- occupation
- business_type
- business_stage

## Other Eligibility Information

- education
- land_ownership

## Rules

1. Never infer information that the user did not provide.
2. Unknown information must be represented as null.
3. Do not invent eligibility information.
4. Normalize synonymous terms.
5. Normalize Indian state names.
6. Normalize monetary values to INR.
7. Keep field names consistent.
8. Support English and Hinglish input.
9. Preserve uncertainty rather than guessing.
10. The NLP model extracts information only. It does not decide scheme eligibility.