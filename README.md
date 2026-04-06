# Weather REST API (Python)

Servicio REST en Python que expone datos meteorologicos consumiendo la API de Open-Meteo.

## Estructura del proyecto

```text
app/
  main.py
  routes/
    weather.py
  services/
    weather_service.py
  utils/
    unit_converter.py
tests/
  test_unit_converter.py
  test_weather_endpoint.py
requirements.txt
README.md
```

## Requisitos

- Python 3.10+

## Instalacion

1. Crear entorno virtual:

```bash
python -m venv .venv
```

2. Activar entorno virtual:

En Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux/macOS:

```bash
source .venv/bin/activate
```

3. Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar la API

```bash
uvicorn app.main:app --reload
```

Endpoint disponible:

- `GET /weather`

Ejemplo de respuesta:

```json
{
  "temperature": { "celsius": 20.0, "fahrenheit": 68.0 },
  "windspeed": { "kmh": 18.0, "ms": 5.0 },
  "timestamp": "2026-04-06T10:00:00Z"
}
```

## Ejecutar tests

```bash
pytest
```

## Notas de implementacion

- Si la API externa falla o responde con datos incompletos, el endpoint devuelve HTTP `503` con un mensaje claro.
- La logica esta separada por capas: rutas (`app/routes`), servicios (`app/services`) y utilidades (`app/utils`).
