class UnitConverter:
    @staticmethod
    def celsiusToFahrenheit(celsius: float) -> float:
        return (celsius * 9 / 5) + 32

    @staticmethod
    def kmhToMs(kmh: float) -> float:
        return kmh / 3.6
