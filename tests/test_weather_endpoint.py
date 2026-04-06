from fastapi.testclient import TestClient

from app.main import app
from app.services.weather_service import ExternalAPIError

client = TestClient(app)


def test_get_weather_success(monkeypatch):
    async def mock_fetch_current_weather():
        return {
            "temperature_celsius": 20.0,
            "windspeed_kmh": 18.0,
            "timestamp": "2026-04-06T10:00:00Z",
        }

    monkeypatch.setattr(
        "app.routes.weather.weather_service.fetch_current_weather",
        mock_fetch_current_weather,
    )

    response = client.get("/weather")

    assert response.status_code == 200
    assert response.json() == {
        "temperature": {"celsius": 20.0, "fahrenheit": 68.0},
        "windspeed": {"kmh": 18.0, "ms": 5.0},
        "timestamp": "2026-04-06T10:00:00Z",
    }


def test_get_weather_external_service_failure(monkeypatch):
    async def mock_fetch_current_weather():
        raise ExternalAPIError("upstream failure")

    monkeypatch.setattr(
        "app.routes.weather.weather_service.fetch_current_weather",
        mock_fetch_current_weather,
    )

    response = client.get("/weather")

    assert response.status_code == 503
    assert response.json() == {
        "detail": "Servicio meteorologico externo no disponible"
    }
