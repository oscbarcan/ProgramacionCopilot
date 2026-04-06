from fastapi import APIRouter, HTTPException

from app.services import weather_service
from app.services.weather_service import ExternalAPIError
from app.utils.unit_converter import UnitConverter

router = APIRouter()


@router.get("/weather")
async def get_weather() -> dict:
    try:
        weather_data = await weather_service.fetch_current_weather()
    except ExternalAPIError as exc:
        raise HTTPException(
            status_code=503,
            detail="Servicio meteorologico externo no disponible",
        ) from exc

    celsius = weather_data["temperature_celsius"]
    kmh = weather_data["windspeed_kmh"]

    return {
        "temperature": {
            "celsius": celsius,
            "fahrenheit": UnitConverter.celsiusToFahrenheit(celsius),
        },
        "windspeed": {
            "kmh": kmh,
            "ms": UnitConverter.kmhToMs(kmh),
        },
        "timestamp": weather_data["timestamp"],
    }
