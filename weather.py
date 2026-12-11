import urllib.request
import urllib.parse
import json


def get_weather(city):
    name = urllib.parse.quote(city)
    geo_url = "https://geocoding-api.open-meteo.com/v1/search?name=" + name + "&count=1"
    with urllib.request.urlopen(geo_url) as response:
        geo = json.loads(response.read())

    place = geo["results"][0]
    lat = place["latitude"]
    lon = place["longitude"]

    url = "https://api.open-meteo.com/v1/forecast?latitude=" + str(lat) + "&longitude=" + str(lon) + "&current=temperature_2m,weather_code"
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())
    temp = data["current"]["temperature_2m"]
    return "The temperature right now in " + city + " is " + str(temp) + " °C."