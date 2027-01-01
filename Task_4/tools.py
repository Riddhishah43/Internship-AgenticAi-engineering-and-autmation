
from datetime import date, datetime
import json
from pathlib import Path
import urllib.request
import urllib.parse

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


def get_weather(city):
    """Fetch current weather using the Open-Meteo API."""

    arguments = {"city": city}

    try:
        # Find the city's coordinates
        location_url = (
            "https://geocoding-api.open-meteo.com/v1/search?"
            + urllib.parse.urlencode({
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            })
        )

        with urllib.request.urlopen(location_url, timeout=15) as response:
            location_data = json.loads(response.read().decode("utf-8"))

        locations = location_data.get("results", [])

        if not locations:
            result = f"City not found: {city}"
        else:
            location = locations[0]
            latitude = location["latitude"]
            longitude = location["longitude"]

            # Fetch current weather
            weather_url = (
                "https://api.open-meteo.com/v1/forecast?"
                + urllib.parse.urlencode({
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": (
                        "temperature_2m,"
                        "relative_humidity_2m,"
                        "apparent_temperature,"
                        "wind_speed_10m"
                    ),
                    "timezone": "auto"
                })
            )

            with urllib.request.urlopen(weather_url, timeout=15) as response:
                weather_data = json.loads(response.read().decode("utf-8"))

            current = weather_data["current"]

            result = {
                "city": location["name"],
                "temperature": f'{current["temperature_2m"]} °C',
                "feels_like": f'{current["apparent_temperature"]} °C',
                "humidity": f'{current["relative_humidity_2m"]}%',
                "wind_speed": f'{current["wind_speed_10m"]} km/h'
            }

    except Exception as e:
        result = f"Weather API error: {str(e)}"

    log_tool_call("get_weather", arguments, result)

    return result
