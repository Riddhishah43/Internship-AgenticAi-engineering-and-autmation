# Version 2: System prompt with few-shot examples

from gemini_setup import get_gemini_client
from test_email import test_emails

client = get_gemini_client()

print("Gemini Prompt Engineering Experiment")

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

for test_case in test_emails:
    customer_email = test_case["email"]

    print(f"\n--- Test Email {test_case['id']} ---")
    print("Customer Email:", customer_email)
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
