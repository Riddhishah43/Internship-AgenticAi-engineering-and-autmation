import json
from google.genai import types

from Task_2.gemini_setup import get_gemini_client
from Task_5.tools import search_github_repositories

github_tool = types.FunctionDeclaration(
    name="search_github_repositories",
    description="Search for public GitHub repositories based on a topic or keyword.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "query": {
                "type": "STRING",
                "description": "Topic or keyword to search for on GitHub."
            }
        },
        "required": ["query"]
    }
)

tools = types.Tool(
    function_declarations=[github_tool]
)

client = get_gemini_client()

model = "gemini-3.5-flash-lite"

chat = client.chats.create(
    model=model,
    config=types.GenerateContentConfig(
        tools=[tools],
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
            disable=True
        )
    )
)

def run_agent():
    print("GitHub Repository Search Agent")
    print("Ask me to find public GitHub repositories.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        response = chat.send_message(user_input)

        while response.function_calls:
            function_response_parts = []

            for function_call in response.function_calls:
                print(f"\nTool called: {function_call.name}")
                print(f"Arguments: {function_call.args}")

                if function_call.name == "search_github_repositories":
                    result = search_github_repositories(
                        **function_call.args
                    )
                else:
                    result = "Unknown tool."

                print(f"Tool result: {result}")

                function_response_parts.append(
                    types.Part.from_function_response(
                        name=function_call.name,
                        response={"result": result}
                    )
                )

            response = chat.send_message(function_response_parts)

        print("\nAgent Response:")
        print(response.text)
        print()


if __name__ == "__main__":
    run_agent()