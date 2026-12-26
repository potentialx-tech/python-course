# Weather for several cities from an API
import requests

URL = "http://localhost:8000/weather"


def get_weather(city):
    params = {"city": city}
    try:
        response = requests.get(URL, params=params, timeout=5)
    except requests.RequestException:
        print(f"{city}: no response from the server")
        return None
    if response.status_code != 200:
        print(f"{city}: error {response.status_code}")
        return None
    return response.json()


for city in ["Monterrey", "Bogotá", "Atlantis"]:
    data = get_weather(city)
    if data is not None:
        print(f"{city}: {data['temperature']} °C, {data['sky']}")
