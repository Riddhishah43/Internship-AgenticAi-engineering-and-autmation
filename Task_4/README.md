# Task 4: Tool Calling

## Objective
Allow Gemini to choose and execute Python tools based on user requests.

## Tools Created

### 1. Calculator
- Performs addition, subtraction, multiplication and division.
- Accepts two numbers and an operation.

### 2. Date Lookup
- Retrieves the current date using Python.

## How It Works
1. User enters a request.
2. Gemini decides which tool is required.
3. Python executes the selected tool.
4. The result is sent back to Gemini.
5. Gemini provides the final response.

## Tool Call Logging
Every tool execution is automatically recorded in `tool_call_log.txt`, including its timestamp, tool name, arguments and result.

## Test Results

| User Request | Tool Selected | Result |
|---|---|---|
| What is 250 multiplied by 4? | Calculator | 1000 |
| What is today's date? | Date Lookup | 2026-12-30 |

## Files
- `main.py` – Gemini agent and tool calling.
- `tools.py` – Python tool functions and logging.
- `tool_call_log.txt` – Recorded tool executions.

## Conclusion
Successfully implemented Gemini function calling with two Python tools. Gemini selected the appropriate tool based on the user's request, executed it and returned the result. Both tool calls were successfully logged.