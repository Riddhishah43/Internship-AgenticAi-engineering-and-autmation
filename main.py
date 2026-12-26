
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Send a prompt to Gemini
try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Hello Gemini! Introduce yourself in two sentences."
    )

    # Print Gemini's response
    print(response.text)

except Exception as e:
    print("Something went wrong while connecting to Gemini.")
    print("Error:", e)
