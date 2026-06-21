import requests
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError("API_KEY not found in .env file")


def get_weather(city):
    url = "https://api.weatherapi.com/v1/current.json"

    try:
        response = requests.get(
            url,
            params={"key": API_KEY, "q": city},
            timeout=5
        )

        if response.status_code != 200:
            print(f"\nHTTP Error: {response.status_code}")
            return None

        data = response.json()

        if "error" in data:
            print(f"\nError: {data['error']['message']}")
            return None

        return data

    except requests.RequestException as e:
        print(f"\nRequest failed: {e}")
        return None


def display_weather(data):
    location = data["location"]
    current = data["current"]

    print("\n" + "=" * 40)
    print("        WEATHER REPORT")
    print("=" * 40)

    print(f"City         : {location['name']}")
    print(f"Country      : {location['country']}")
    print(f"Condition    : {current['condition']['text']}")
    print(f"Temperature  : {current['temp_c']} °C")
    print(f"Feels Like   : {current['feelslike_c']} °C")
    print(f"Humidity     : {current['humidity']} %")
    print(f"Wind Speed   : {current['wind_kph']} km/h")

    print("=" * 40)


def main():
    city = input("Enter city name: ").strip()

    if not city:
        print("City name cannot be empty")
        return

    weather = get_weather(city)

    if weather:
        display_weather(weather)


if __name__ == "__main__":
    main()