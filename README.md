📘 LLM-Based Input Validator
Overview

This project implements an LLM-powered input validation system that validates a user profile JSON object using prompt engineering only.

All validation logic is delegated entirely to a Large Language Model (LLM).
No traditional validation libraries, regular expressions, or hardcoded rules are used.

The system returns strict, structured JSON output suitable for automation and integration into real-world systems.

Objective

Validate user profile input using an LLM

Enforce strict output schema discipline

Avoid rule-based or regex-based validation

Demonstrate prompt engineering for structured reasoning

Provide reproducible evaluation setup

Input Schema

The validator accepts a JSON file containing a user profile with the following fields:

{
  "name": string | null,
  "email": string | null,
  "age": number | null,
  "country": string | null,
  "phone": string | null
}


Fields may be present or missing

Validation is applied only to provided fields

No missing data is inferred

Output Schema (Strict)

The system always returns a JSON object in the following format:

{
  "is_valid": boolean,
  "errors": string[],
  "warnings": string[]
}


is_valid indicates overall validity

errors contains hard validation failures

warnings contains soft validation signals

No additional fields are ever returned.

Validation Design

The LLM evaluates input based on high-level, real-world constraints, such as:

Meaningful presence of required fields

International data standards

Reasonable values for user profile data

Detection of low-quality or risky inputs

Low-level rules are intentionally avoided to ensure flexibility and real-world robustness.

Tech Stack

Python 3.10+

OpenAI API (LLM inference)

Prompt engineering for validation logic

Promptfoo for prompt evaluation

Node.js (required by Promptfoo)

Project Structure
llm-input-validator/
│
├── validate_user.py
├── prompt.txt
├── README.md
├── requirements.txt
├── .gitignore
│
└── evals/
    └── promptfooconfig.yaml

Setup Instructions
1. Install Python dependencies
pip install -r requirements.txt

2. Environment configuration

Create a .env file in the project root:

OPENAI_API_KEY=your_api_key_here


The API key is read from environment variables and is never hardcoded.

Running the Validator
Example input (user.json)
{
  "name": "",
  "email": "user@gmail",
  "age": 16,
  "country": "India",
  "phone": "99999"
}

Run the script
python validate_user.py user.json

Example output
{
  "is_valid": false,
  "errors": [
    "name is required",
    "email is not a valid email address",
    "country must be a valid ISO-2 country code",
    "phone number is not in E.164 format"
  ],
  "warnings": [
    "age is below recommended minimum"
  ]
}

Prompt Evaluation

Prompt behavior was evaluated using Promptfoo to ensure:

Structured output consistency

No hallucinated fields

Deterministic behavior across inputs

Run evaluation
npx promptfoo eval -c evals/promptfooconfig.yaml

View evaluation results
promptfoo view


The evaluation interface displays prompt inputs, model outputs, and structured responses.

Design Considerations

No validation libraries are used

All validation logic is inferred by the LLM

Output schema is strictly enforced

Missing fields are ignored

The system fails safely on unexpected output

Use Cases

Backend input validation

Data ingestion pipelines

Pre-processing user profile data

Validation layer for APIs

Real-world data quality checks

Conclusion

This project demonstrates how LLMs can be used as primary validators using prompt engineering and structured outputs.
It focuses on correctness, clarity, and real-world applicability rather than hardcoded rule systems.

Author

Anuj Sunil Padhar
