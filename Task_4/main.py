
from google.genai import types

from Task_2.gemini_setup import get_gemini_client
from Task_4.tools import calculator, get_current_date, get_weather


client = get_gemini_client()

MODEL = "gemini-3.5-flash-lite"


# Define the calculator tool
calculator_tool = types.FunctionDeclaration(
    name="calculator",
    description="Perform basic mathematical calculations.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "a": {"type": "NUMBER"},
            "b": {"type": "NUMBER"},
            "operation": {
                "type": "STRING",
                "enum": ["add", "subtract", "multiply", "divide"]
            }
        },
        "required": ["a", "b", "operation"]
    }
)


# Define the date lookup tool
date_tool = types.FunctionDeclaration(
    name="get_current_date",
    description="Get today's current date.",
    parameters={
        "type": "OBJECT",
        "properties": {},
        "required": []
    }
)

# Define the weather tool
weather_tool = types.FunctionDeclaration(
    name="get_weather",
    description="Get current weather information for a city.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "city": {
                "type": "STRING",
                "description": "Name of the city"
            }
        },
        "required": ["city"]
    }
)

tools = types.Tool(
    function_declarations=[
        calculator_tool,
        date_tool,
        weather_tool
    ]
)


def run_agent(user_prompt):

    chat = client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(
            tools=[tools]
        )
    )

    response = chat.send_message(user_prompt)

    while response.function_calls:

        function_response_parts = []

        # Process every tool call in the current turn
        for function_call in response.function_calls:

            print(f"\nTool called: {function_call.name}")
            print(f"Arguments: {function_call.args}")

            if function_call.name == "calculator":
                result = calculator(**function_call.args)

            elif function_call.name == "get_current_date":
                result = get_current_date()

            elif function_call.name == "get_weather":
                result = get_weather(**function_call.args)

            else:
                result = "Unknown tool."

            print(f"Tool result: {result}")

            # Collect all tool results
            function_response_parts.append(
                types.Part.from_function_response(
                    name=function_call.name,
                    response={"result": result}
                )
            )

        # Send all tool results back together
        response = chat.send_message(function_response_parts)

    print("\nAgent Response:")
    print(response.text)


if __name__ == "__main__":

    print("Task 4: Gemini Tool Calling Agent")

    user_prompt = input("\nEnter your request: ")

    try:
        run_agent(user_prompt)

    except Exception as e:
        print(f"Something went wrong: {e}")
