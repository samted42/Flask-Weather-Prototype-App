import pytest
from bs4 import BeautifulSoup
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_homepage_ui_elements(client):
    response = client.get("/")
    soup = BeautifulSoup(response.data, "html.parser")

    assert response.status_code == 200
    assert soup.find("h1").text.strip() == "Current Weather"

    form = soup.find("form")
    assert form is not None
    assert form["method"].lower() == "post"

    city_input = soup.find("input", {"name": "city"})
    assert city_input is not None
    assert city_input["placeholder"] == "e.g. London"
    assert city_input["id"] == "city"

    button = soup.find("button", {"type": "submit"})
    assert button is not None
    assert "Get Weather" in button.text


def test_prototype_weather_card_ui(client, monkeypatch):
    monkeypatch.setenv("OPENWEATHERMAP_API_KEY", "your_openweathermap_api_key_here")
    response = client.post("/", data={"city": "test city"})
    soup = BeautifulSoup(response.data, "html.parser")

    weather_card = soup.find("div", {"class": "weather-card"})
    assert weather_card is not None

    city_text = weather_card.find("strong").text.strip()
    assert city_text == "Test City"

    assert "Partly cloudy" in weather_card.text
    assert weather_card.find("div", {"class": "temperature"}).text.strip() == "21°C"
    assert "Feels like" in weather_card.text
    assert "Humidity64%" in weather_card.text
    assert "Wind5.2 m/s" in weather_card.text

    icon = weather_card.find("img")
    assert icon is not None
    assert "03d@2x.png" in icon["src"]


def test_error_message_display(client):
    response = client.post("/", data={"city": ""})
    soup = BeautifulSoup(response.data, "html.parser")

    error_box = soup.find("div", {"class": "message error"})
    assert error_box is not None
    assert "Please enter a city name." in error_box.text

    assert soup.find("div", {"class": "weather-card"}) is None
