# read version from installed package
from importlib.metadata import version
__version__ = version("weather_bs3743")

from .weather_bs3743 import (celsius_to_fahrenheit, summarize_temperatures, clean_readings)