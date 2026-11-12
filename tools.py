
from datetime import datetime
import requests

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text


def get_user_city():
    return "Bhopal"


# TOOLS is a list of dictionaries that defines the tools available to the assistant.
TOOLS=[
    {
        "type":"function",
        "function":{
            "name": "get_current_time",
            "description":"Returns the current date and time in the formatted string.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name": "get_city_weather",
            "description":"Returns the weather of the specified city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City to get weather for."
                    },
                },
                "required": ["city"]
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name": "get_user_city",
            "description":"Returns the city where the user lives. Use this when user says 'my city', 'my home', 'where I live' or 'my location' without naming the city.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
]


FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time": get_current_time,
    "get_city_weather": get_city_weather,
    "get_user_city": get_user_city,
}
