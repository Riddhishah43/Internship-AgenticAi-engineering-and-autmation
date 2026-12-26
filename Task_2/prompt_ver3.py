
import os
import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key from the main project folder's .env file
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Create Gemini client
client = genai.Client(api_key=api_key)

print("Gemini Prompt Engineering Experiment - Version 3")

# VERSION 3: Structured Prompting with JSON

system_prompt_v3 = """
You are an expert customer support email classifier.

Your task is to classify customer emails accurately.

Follow these categories:
- Order Inquiry
- Refund Request
- Product Complaint
- General Inquiry

Priority must be:
- Low
- Medium
- High

Sentiment must be:
- Positive
- Neutral
- Negative

Examples:

Example 1:
Email: "Where is my order? It was supposed to arrive yesterday."
Output:
{
  "category": "Order Inquiry",
  "priority": "Medium",
  "sentiment": "Neutral",
  "suggested_action": "Check the order tracking status."
}

Example 2:
Email: "I want my money back. The product is not what I ordered."
Output:
{
  "category": "Refund Request",
  "priority": "High",
  "sentiment": "Negative",
  "suggested_action": "Review the order and initiate the refund process."
}

Example 3:
Email: "My headphones arrived broken. Please help."
Output:
{
  "category": "Product Complaint",
  "priority": "High",
  "sentiment": "Negative",
  "suggested_action": "Apologize and arrange a replacement or refund."
}

Classify the new customer email using the same structure.
Return only valid JSON.
Do not include Markdown formatting or additional explanations.
"""

# Customer email
customer_email = """
I ordered a laptop last week, but it still hasn't arrived.
Please check my order status.
"""

# Define the expected JSON structure
response_schema = {
    "type": "OBJECT",
    "properties": {
        "category": {"type": "STRING"},
        "priority": {"type": "STRING"},
        "sentiment": {"type": "STRING"},
        "suggested_action": {"type": "STRING"}
    },
    "required": [
        "category",
        "priority",
        "sentiment",
        "suggested_action"
    ]
}

# Send prompt to Gemini
try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt_v3,
            response_mime_type="application/json",
            response_schema=response_schema
        ),
        contents=customer_email
    )

    print("\nVERSION 3 OUTPUT:")

    # Parse and display JSON
    result = json.loads(response.text)
    print(json.dumps(result, indent=4))

except Exception as e:
    print("Something went wrong:", e)
