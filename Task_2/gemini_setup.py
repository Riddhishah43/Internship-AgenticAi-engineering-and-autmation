
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai


def get_gemini_client():
    """
    Loads the Gemini API key and creates a Gemini client.
    """
    # Find the .env file in the main project folder
    env_path = Path(__file__).resolve().parent.parent / ".env"
    load_dotenv(env_path)

    # Get the API key
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found in .env file!")

    # Create and return Gemini client
    client = genai.Client(api_key=api_key)

    return client
