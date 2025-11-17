import requests
import csv
from datetime import datetime

# To fetch the weather data from the url
def fetch_weather(city: str, api_key: str) -> dict:
    """Fetch weather data from OpenWeatherMap API."""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 404:
            return {"error": "City not found."}
        if response.status_code != 200:
            return {"error": f"API error: {response.status_code}"}

        return response.json()

    except requests.exceptions.Timeout:
        return {"error": "Request timed out. Try again later."}

    except requests.exceptions.ConnectionError:
        return {"error": "Network error. Check your connection."}

    except Exception as e:
        return {"error": f"Unexpected error: {e}"}


# To analyse the taken weather data
def analyze_weather(weather_data: dict) -> str:
    """Generate a summary of weather based on temperature, wind, humidity."""

    if "error" in weather_data:
        return weather_data["error"]

    try:
        temp = weather_data["main"]["temp"]
        wind = weather_data["wind"]["speed"]
        humidity = weather_data["main"]["humidity"]

        # Temperature classification
        if temp <= 10:
            summary = "Cold (≤10°C)"
        elif 11 <= temp <= 24:
            summary = "Mild (11–24°C)"
        else:
            summary = "Hot (≥25°C)"

        # Give Warnings
        if wind > 10:
            summary += " | High wind alert!"
        if humidity > 80:
            summary += " | Humid conditions!"

        return summary

    except KeyError:
        return "Invalid data format received from API."

    except Exception as e:
        return f"Error analyzing data: {e}"


# To save the weather data to the csv file
def log_weather(city: str, api_key: str, filename: str):
    weather = fetch_weather(city, api_key)
    summary = analyze_weather(weather)

    # Safely extract fields
    if "error" in weather:
        print(f"Cannot log weather: {weather['error']}")
        return

    try:
        temp = weather["main"]["temp"]
        humidity = weather["main"]["humidity"]
        wind = weather["wind"]["speed"]
        desc = weather["weather"][0]["description"]
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Append to CSV
        with open(filename, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, city, temp, humidity, wind, desc, summary])

        print(f"Weather logged for {city}: {summary}")

    except Exception as e:
        print(f"Error writing to file: {e}")


api_key = "593fd3f912b7bda2ca831ba9d457bea8"
city = input("Enter the city name:")
log_weather(city, api_key, "weather_log.csv")
