"""Simple unit conversions."""


def km_to_miles(km: float) -> float:
    return round(km * 0.621371, 2)


def celsius_to_fahrenheit(degrees: float) -> float:
    return round(degrees * 9 / 5 + 32, 1)
