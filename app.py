<<<<<<< HEAD
import os
import requests
from dotenv import load_dotenv
from flask import Flask, render_template, request

load_dotenv()
app = Flask(__name__)

API_KEY_PLACEHOLDER = "your_openweathermap_api_key_here"

OPENWEATHERMAP_API_KEY = os.environ.get("OPENWEATHERMAP_API_KEY")
if OPENWEATHERMAP_API_KEY and OPENWEATHERMAP_API_KEY.strip() != API_KEY_PLACEHOLDER:
    print("OPENWEATHERMAP_API_KEY loaded from environment.")
    print(f"OPENWEATHERMAP_API_KEY length: {len(OPENWEATHERMAP_API_KEY)} characters")
else:
    print("OPENWEATHERMAP_API_KEY not loaded or is a placeholder; using prototype mock weather data.")

WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"


def load_api_key():
    return os.environ.get("OPENWEATHERMAP_API_KEY")


def get_mock_weather(city_name: str):
    return {
        "city": city_name.title(),
        "temperature": 21,
        "description": "Partly cloudy",
        "humidity": 64,
        "wind_speed": 5.2,
        "icon": "03d",
        "source": "prototype",
    }


def get_weather(city_name: str):
    openweathermap_api_key = load_api_key()
    if not openweathermap_api_key or openweathermap_api_key.strip() == API_KEY_PLACEHOLDER:
        weather = get_mock_weather(city_name)
        return weather, None

    params = {
        "q": city_name,
        "appid": openweathermap_api_key,
        "units": "metric",
    }

    try:
        response = requests.get(WEATHER_API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        weather = {
            "city": f"{data.get('name')}, {data.get('sys', {}).get('country')}",
            "temperature": data.get("main", {}).get("temp"),
            "description": data.get("weather", [])[0].get("description", "").title(),
            "humidity": data.get("main", {}).get("humidity"),
            "wind_speed": data.get("wind", {}).get("speed"),
            "icon": data.get("weather", [])[0].get("icon"),
            "source": "openweathermap",
        }

        return weather, None
    except requests.exceptions.HTTPError as exc:
        if response.status_code == 401:
            return None, "Invalid OpenWeatherMap API key. Please check your API key and try again."
        if response.status_code == 404:
            return None, "City not found. Please check the spelling and try again."
        try:
            error_data = response.json()
            error_message = error_data.get("message")
        except ValueError:
            error_message = None
        if error_message:
            return None, f"Weather service error {response.status_code}: {error_message}"
        return None, f"Weather service returned an error: {response.status_code}."
    except requests.exceptions.RequestException:
        return None, "Unable to reach the weather service. Please try again later."


@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None
    city = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()
        if city:
            weather, error = get_weather(city)
        else:
            error = "Please enter a city name."

    return render_template("index.html", weather=weather, error=error, city=city)


if __name__ == "__main__":
    app.run(debug=True)
=======
import os
import requests
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv
from flask import Flask, render_template, request

load_dotenv()
app = Flask(__name__)

API_KEY_PLACEHOLDER = "your_openweathermap_api_key_here"

OPENWEATHERMAP_API_KEY = os.environ.get("OPENWEATHERMAP_API_KEY")
if OPENWEATHERMAP_API_KEY and OPENWEATHERMAP_API_KEY.strip() != API_KEY_PLACEHOLDER:
    print("OPENWEATHERMAP_API_KEY loaded from environment.")
    print(f"OPENWEATHERMAP_API_KEY length: {len(OPENWEATHERMAP_API_KEY)} characters")
else:
    print("OPENWEATHERMAP_API_KEY not loaded or is a placeholder; using prototype mock weather data.")

WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"
WEATHER_ICON_URL = "https://openweathermap.org/img/wn/{icon}@2x.png"


def load_api_key():
    return os.environ.get("OPENWEATHERMAP_API_KEY")


def format_local_time(timestamp: int | None, timezone_offset: int | None):
    if timestamp is None:
        return "N/A"

    offset = timezone_offset or 0
    local_time = datetime.fromtimestamp(timestamp, tz=timezone.utc) + timedelta(seconds=offset)
    return local_time.strftime("%I:%M %p").lstrip("0")


def get_mock_weather(city_name: str):
    return {
        "city": city_name.title(),
        "temperature": 21,
        "feels_like": 20,
        "description": "Partly cloudy",
        "humidity": 64,
        "wind_speed": 5.2,
        "pressure": 1014,
        "sunrise": "6:15 AM",
        "sunset": "8:42 PM",
        "icon": "03d",
        "source": "prototype",
    }


def get_weather(city_name: str):
    openweathermap_api_key = load_api_key()
    if not openweathermap_api_key or openweathermap_api_key.strip() == API_KEY_PLACEHOLDER:
        weather = get_mock_weather(city_name)
        return weather, None

    params = {
        "q": city_name,
        "appid": openweathermap_api_key,
        "units": "metric",
    }

    try:
        response = requests.get(WEATHER_API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        weather = {
            "city": f"{data.get('name')}, {data.get('sys', {}).get('country')}",
            "temperature": data.get("main", {}).get("temp"),
            "feels_like": data.get("main", {}).get("feels_like"),
            "description": data.get("weather", [])[0].get("description", "").title(),
            "humidity": data.get("main", {}).get("humidity"),
            "wind_speed": data.get("wind", {}).get("speed"),
            "pressure": data.get("main", {}).get("pressure"),
            "sunrise": format_local_time(data.get("sys", {}).get("sunrise"), data.get("timezone")),
            "sunset": format_local_time(data.get("sys", {}).get("sunset"), data.get("timezone")),
            "icon": data.get("weather", [])[0].get("icon"),
            "source": "openweathermap",
        }

        return weather, None
    except requests.exceptions.HTTPError as exc:
        if response.status_code == 401:
            return None, "Invalid OpenWeatherMap API key. Please check your API key and try again."
        if response.status_code == 404:
            return None, "City not found. Please check the spelling and try again."
        try:
            error_data = response.json()
            error_message = error_data.get("message")
        except ValueError:
            error_message = None
        if error_message:
            return None, f"Weather service error {response.status_code}: {error_message}"
        return None, f"Weather service returned an error: {response.status_code}."
    except requests.exceptions.RequestException:
        return None, "Unable to reach the weather service. Please try again later."


@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None
    city = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()
        if city:
            weather, error = get_weather(city)
        else:
            error = "Please enter a city name."

    return render_template("index.html", weather=weather, error=error, city=city)


if __name__ == "__main__":
    app.run(debug=True)
>>>>>>> 1ad994d (Initial Flask weather app scaffold)
