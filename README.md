<<<<<<< HEAD
# Flask Weather Prototype

A simple Flask weather app that accepts a city name and displays current weather information.

## Features
- City search form
- Weather display with icon
- Prototype mode when no OpenWeatherMap API key is provided
- Live OpenWeatherMap mode when a valid API key is set

## Requirements
- Python 3.11+ recommended
- `Flask`
- `requests`
- `python-dotenv`

## Setup
1. Open the app folder:
   ```powershell
   cd "c:\Users\Dell i5 5th Gen\Documents\My_VS_Code_Training\Flask_App"
   ```
2. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
3. Configure the API key in `.env`:
   - Open `.env`
   - Replace the placeholder value with your OpenWeatherMap API key
   ```text
   OPENWEATHERMAP_API_KEY=YOUR_REAL_OPENWEATHERMAP_API_KEY
   ```
   - If you do not have a key yet, leave the placeholder and the app will run in prototype mode.

## Running the app
```powershell
python app.py
```

Then open:

```text
http://127.0.0.1:5000/
```

## Notes
- If a valid OpenWeatherMap API key is set, the app will fetch live weather data.
- If the API key is missing or still the placeholder value, the app will return prototype weather data for a better demo experience.
- The Flask server runs in development mode with an interactive debugger PIN.

## Files
- `app.py` — Flask application logic
- `templates/index.html` — HTML template for the search form and weather display
- `requirements.txt` — app dependencies
- `.env.example` — example environment file
- `.env` — local environment settings (API key)
=======
# Flask Weather Prototype

A simple Flask weather app that accepts a city name and displays current weather information.

## Features
- City search form
- Weather display with icon
- Prototype mode when no OpenWeatherMap API key is provided
- Live OpenWeatherMap mode when a valid API key is set

## Requirements
- Python 3.11+ recommended
- `Flask`
- `requests`
- `python-dotenv`

## Setup
1. Open the app folder:
   ```powershell
   cd "c:\Users\Dell i5 5th Gen\Documents\My_VS_Code_Training\Flask_App"
   ```
2. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
3. Configure the API key in `.env`:
   - Open `.env`
   - Replace the placeholder value with your OpenWeatherMap API key
   ```text
   OPENWEATHERMAP_API_KEY=YOUR_REAL_OPENWEATHERMAP_API_KEY
   ```
   - If you do not have a key yet, leave the placeholder and the app will run in prototype mode.

## Running the app
```powershell
python app.py
```

Then open:

```text
http://127.0.0.1:5000/
```

## Notes
- If a valid OpenWeatherMap API key is set, the app will fetch live weather data.
- If the API key is missing or still the placeholder value, the app will return prototype weather data for a better demo experience.
- The Flask server runs in development mode with an interactive debugger PIN.

## Files
- `app.py` — Flask application logic
- `templates/index.html` — HTML template for the search form and weather display
- `requirements.txt` — app dependencies
- `.env.example` — example environment file
- `.env` — local environment settings (API key)
>>>>>>> 1ad994d (Initial Flask weather app scaffold)
