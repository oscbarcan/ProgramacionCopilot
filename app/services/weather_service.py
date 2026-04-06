from datetime import datetime, timezone

import httpx

OPEN_METEO_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=39.47&longitude=-0.38&current_weather=true"
)


class ExternalAPIError(Exception):
    pass


async def fetch_current_weather() -> dict:
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(OPEN_METEO_URL)
            response.raise_for_status()
            payload = response.json()
    except (httpx.RequestError, httpx.HTTPStatusError) as exc:
        raise ExternalAPIError("No se pudo obtener la informacion meteorologica externa") from exc

    current = payload.get("current_weather")
    if not current:
        raise ExternalAPIError("La API externa no devolvio datos de clima actuales")

    temperature = current.get("temperature")
    windspeed = current.get("windspeed")
    timestamp = current.get("time")

    if temperature is None or windspeed is None:
        raise ExternalAPIError("La API externa devolvio datos incompletos")

    if not timestamp:
        timestamp = datetime.now(timezone.utc).isoformat()

    return {
        "temperature_celsius": float(temperature),
        "windspeed_kmh": float(windspeed),
        "timestamp": timestamp,
    }
