import json
import sys
import os
from dotenv import load_dotenv
from openai import OpenAI

# LOAD .env FIRST
load_dotenv()

# NOW create client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def load_prompt():
    with open("prompt.txt", "r") as f:
        return f.read()

def validate_input(user_data):
    prompt = load_prompt()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": json.dumps(user_data)}
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    try:
        result = json.loads(content)

        # STRICT schema enforcement
        if set(result.keys()) != {"is_valid", "errors", "warnings"}:
            raise ValueError("Invalid schema")

        return result

    except Exception:
        return {
            "is_valid": False,
            "errors": ["Invalid LLM response format"],
            "warnings": []
        }

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python validate_user.py user.json")
        sys.exit(1)

    with open(sys.argv[1], "r") as f:
        user_data = json.load(f)

    output = validate_input(user_data)
    print(json.dumps(output, indent=2))
