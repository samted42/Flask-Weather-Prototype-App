import os
import pytest
import requests
from unittest.mock import patch, Mock
from app import app, get_mock_weather, get_weather


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_get_mock_weather():
    weather = get_mock_weather("london")
    assert weather["city"] == "London"
    assert weather["temperature"] == 21
    assert weather["description"] == "Partly cloudy"
    assert weather["source"] == "prototype"


def test_index_get(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Current Weather" in response.data


def test_post_empty_city(client):
    response = client.post("/", data={"city": ""})
    assert response.status_code == 200
    assert b"Please enter a city name." in response.data


def test_post_prototype_weather(client, monkeypatch):
    monkeypatch.setenv("OPENWEATHERMAP_API_KEY", "your_openweathermap_api_key_here")
    response = client.post("/", data={"city": "test city"})
    assert response.status_code == 200
    assert b"Partly cloudy" in response.data
    assert b"Prototype" not in response.data


def test_get_weather_401_key_invalid(monkeypatch):
    monkeypatch.setenv("OPENWEATHERMAP_API_KEY", "invalid_key")
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError()
    mock_response.status_code = 401
    mock_response.json.return_value = {"message": "Invalid API key"}

    with patch("app.requests.get", return_value=mock_response):
        _, error = get_weather("London")
        assert error == "Invalid OpenWeatherMap API key. Please check your API key and try again."


def test_get_weather_404_city_not_found(monkeypatch):
    monkeypatch.setenv("OPENWEATHERMAP_API_KEY", "valid_key")
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError()
    mock_response.status_code = 404
    mock_response.json.return_value = {"message": "city not found"}

    with patch("app.requests.get", return_value=mock_response):
        _, error = get_weather("InvalidCity")
        assert error == "City not found. Please check the spelling and try again."


def test_get_weather_response_parsing(monkeypatch):
    monkeypatch.setenv("OPENWEATHERMAP_API_KEY", "valid_key")
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {
        "name": "London",
        "sys": {"country": "GB"},
        "main": {"temp": 15, "humidity": 55},
        "wind": {"speed": 3.5},
        "weather": [{"description": "clear sky", "icon": "01d"}],
    }

    with patch("app.requests.get", return_value=mock_response):
        weather, error = get_weather("London")
        assert error is None
        assert weather["city"] == "London, GB"
        assert weather["temperature"] == 15
        assert weather["description"] == "Clear Sky"
        assert weather["icon"] == "01d"
        assert weather["source"] == "openweathermap"
