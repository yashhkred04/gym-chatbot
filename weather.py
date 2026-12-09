import urllib.request
import json


def get_weather():
    url = "https://api.open-meteo.com/v1/forecast?latitude=32.78&longitude=-96.80&current=temperature_2m,weather_code"
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())
    temp = data["current"]["temperature_2m"]
    return "The temperature right now in Dallas is " + str(temp) + " °C."