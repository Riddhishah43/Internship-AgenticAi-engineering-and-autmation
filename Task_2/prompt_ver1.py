# VERSION 1: Basic System Prompt

from gemini_setup import get_gemini_client
from test_email import test_emails

client = get_gemini_client()

print("Gemini Prompt Engineering Experiment")

system_prompt_v1 = """
You are a customer support email classifier.

Read the customer's email and identify:
1. The category of the email.
2. The priority level: Low, Medium, or High.
3. The sentiment: Positive, Neutral, or Negative.
4. The suggested action for the customer support team.

Be accurate and concise.
"""

for test_case in test_emails:
    customer_email = test_case["email"]

    print(f"\n--- Test Email {test_case['id']} ---")
    print("Customer Email:", customer_email)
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