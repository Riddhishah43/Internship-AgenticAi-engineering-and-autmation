
from datetime import date, datetime
import json
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent / "tool_call_log.txt"


def log_tool_call(tool_name, arguments, result):
    """Save every tool call to a log file."""

    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "tool": tool_name,
        "arguments": arguments,
        "result": result
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(log_entry) + "\n")


def calculator(a, b, operation):
    """Perform a basic mathematical calculation."""

    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            result = "Error: Cannot divide by zero."
        else:
            result = a / b
    else:
        result = "Invalid operation."

    log_tool_call(
        "calculator",
        {"a": a, "b": b, "operation": operation},
        result
    )

    return result


def get_current_date():
    """Return today's date."""

    result = date.today().isoformat()

    log_tool_call(
        "get_current_date",
        {},
        result
    )

    return result
