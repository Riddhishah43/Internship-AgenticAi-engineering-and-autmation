# Task 4: Tool Calling

## Objective
Allow Gemini to choose and execute Python tools based on user requests.

## Tools Created

### 1. Calculator
- Performs addition, subtraction, multiplication and division.
- Accepts two numbers and an operation.

### 2. Date Lookup
- Retrieves the current date using Python.

### 3. Weather API
- Retrieves current weather information for a given city.
- Uses the Open-Meteo Geocoding API to find city coordinates.
- Uses the Open-Meteo Forecast API to retrieve:
  - Temperature
  - Feels-like temperature
  - Humidity
  - Wind speed

## How It Works
1. User enters a request.
2. Gemini decides which tool or tools are required.
3. Python executes the selected tools.
4. Tool results are sent back to Gemini.
5. Gemini provides the final response.

The agent can handle multiple tool calls in a single turn and also answer general questions without using any tools.

## Tool Call Logging
Every tool execution is automatically recorded in `tool_call_log.txt`, including its timestamp, tool name, arguments and result.

## Test Results

| User Request | Tool Selected | Result |
|---|---|---|
| What is 250 multiplied by 4? | Calculator | 1000 |
| What is today's date? | Date Lookup | Current date retrieved |
| What is today's date, and what will the date be 10 days from today? | Date Lookup + Calculator | Both tools executed |
| Explain what an AI agent is in one sentence. | No tool | Direct response |
| What is the current weather in Ahmedabad? | Weather API | Weather information retrieved successfully |

## How to Run

1. Open the terminal in the main project folder.
2. Activate the virtual environment.
3. Run the agent:

   ```bash
   python -m Task_4.main
   ```

4. Enter a question when prompted.

**Note:** Run the command from the main project folder so that Python imports work correctly.

## Files
- `main.py` – Gemini agent and tool calling.
- `tools.py` – Python tool functions, Weather API integration and logging.
- `tool_call_log.txt` – Recorded tool executions.

## Screenshot
The screenshot of the successful Weather API execution is saved in the project's `screenshots` folder.

## Conclusion
Successfully implemented Gemini function calling with three Python tools: Calculator, Date Lookup and Weather API. Gemini can select the appropriate tool, execute multiple tools when required, process their results and provide a final response. A general question can also be answered without calling any tool. All tool executions are automatically logged.