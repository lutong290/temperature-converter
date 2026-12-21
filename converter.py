"""Temperature conversion utilities."""

import os

ABSOLUTE_ZERO_C = -273.15


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit. Raises ValueError below absolute zero."""
    _check_celsius(celsius)
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius. Raises ValueError below absolute zero."""
    celsius = (fahrenheit - 32) * 5 / 9
    _check_celsius(celsius)
    return celsius


def celsius_to_kelvin(celsius: float) -> float:
    """Convert Celsius to Kelvin. Raises ValueError below absolute zero."""
    _check_celsius(celsius)
    return celsius + 273.15


def _check_celsius(celsius: float) -> None:
    if celsius < ABSOLUTE_ZERO_C:
        raise ValueError("Temperature below absolute zero")