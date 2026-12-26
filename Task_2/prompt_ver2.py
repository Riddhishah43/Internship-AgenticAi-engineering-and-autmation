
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

# Version 2: System prompt with few-shot examples
system_prompt_v2 = """
You are a customer support email classifier.

Classify customer emails using the following categories:
- Order Inquiry
- Refund Request
- Product Complaint
- General Inquiry

Follow these rules:
1. Priority must be Low, Medium, or High.
2. Sentiment must be Positive, Neutral, or Negative.
3. Also provide a suggested_action explaining what the customer support team should do.
4. Keep the output clear and concise.

Here are some examples:

Example 1:
Email: "Where is my order? It was supposed to arrive yesterday."
Category: Order Inquiry
Priority: Medium
Sentiment: Neutral
Suggested Action: Check the order tracking status.

Example 2:
Email: "I want my money back. The product is not what I ordered."
Category: Refund Request
Priority: High
Sentiment: Negative
Suggested Action: Review the order and initiate the refund process.

Example 3:
Email: "My headphones arrived broken. Please help."
Category: Product Complaint
Priority: High
Sentiment: Negative
Suggested Action: Apologize and arrange a replacement or refund.

Now classify the customer's email using the same format.
"""

# Customer email used for all three prompt versions
customer_email = """
I ordered a laptop last week, but it still hasn't arrived.
Please check my order status.
"""

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        config={
            "system_instruction": system_prompt_v2
        },
        contents=customer_email
    )

    print("\nVERSION 2 OUTPUT:\n")
    print(response.text)

except Exception as e:
    print("An error occurred:", e)
