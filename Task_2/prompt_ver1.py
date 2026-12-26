import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load API key from the main project folder's .env file
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

print("Gemini Prompt Engineering Experiment")

# VERSION 1: Basic System Prompt

system_prompt_v1 = """
You are a customer support email classifier.

Read the customer's email and identify:
1. The category of the email.
2. The priority level: Low, Medium, or High.
3. The sentiment: Positive, Neutral, or Negative.
4. The suggested action for the customer support team.

Be accurate and concise.
"""

customer_email = """
I ordered a laptop last week, but it still hasn't arrived.
Please check my order status.
"""
# Send the email and system prompt to Gemini
try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        config={
            "system_instruction": system_prompt_v1
        },
        contents=customer_email
    )

    print("\nVERSION 1 OUTPUT:")
    print(response.text)

except Exception as e:
    print("Something went wrong:", e)