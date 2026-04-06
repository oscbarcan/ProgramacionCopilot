import pytest

from app.utils.unit_converter import UnitConverter


@pytest.mark.parametrize(
    "celsius,expected",
    [
        (25, 77),
        (0, 32),
        (-10, 14),
    ],
)
def test_celsius_to_fahrenheit(celsius, expected):
    assert UnitConverter.celsiusToFahrenheit(celsius) == pytest.approx(expected)


@pytest.mark.parametrize(
    "kmh,expected",
    [
        (36, 10),
        (0, 0),
        (-18, -5),
    ],
)
def test_kmh_to_ms(kmh, expected):
    assert UnitConverter.kmhToMs(kmh) == pytest.approx(expected)
