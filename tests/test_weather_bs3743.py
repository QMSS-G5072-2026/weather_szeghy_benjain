"""Tests for the weather_bs3743 package (copied from HW6)."""

import pandas as pd
import pytest
from pandas.testing import assert_frame_equal

import weather_bs3743
from weather_bs3743.weather_bs3743 import (
    celsius_to_fahrenheit,
    clean_readings,
    summarize_temperatures,
)


def test_version_is_defined():
    assert isinstance(weather_bs3743.__version__, str)


# =============================================================================
# PART 1: UNIT TESTS
# =============================================================================


@pytest.mark.parametrize(
    "celsius, expected",
    [
        (0, 32.0),  # freezing
        (100, 212.0),  # boiling
        (-40, -40.0),
        (37, 98.6),  # body temperature (float rounding -> needs approx)
        (21.5, 70.7),
        (-273.15, -459.67),  # absolute zero
    ],
)
def test_celsius_to_fahrenheit(celsius, expected):
    """One assertion (using pytest.approx) that works for every case."""
    assert celsius_to_fahrenheit(celsius) == pytest.approx(expected)


@pytest.mark.parametrize(
    "bad_input, expected_error",
    [
        ("yo mamma", TypeError),
        (-9999999, ValueError),
        (pd.DataFrame(), TypeError),
        (True, TypeError)
    ],
)
def test_celsius_to_fahrenheit_invalid(bad_input, expected_error):
    """One pytest.raises block that works for every case."""
    with pytest.raises(expected_error):
        celsius_to_fahrenheit(bad_input)


def test_summarize_temperatures():
    """
    Use the Arrange / Act / Assert pattern to test a list that contains one NaN.
    Check all four keys of the returned dictionary.
    """
    temps = [10.0, float("nan"), 20.0, 30.0]

    result = summarize_temperatures(temps)

    assert result == {"mean": 20.0, "min": 10.0, "max": 30.0, "n_missing": 1}


# =============================================================================
# PART 2: FIXTURES
# =============================================================================


@pytest.fixture
def raw_readings():
    """Return the station DataFrame given in Part 2 of hw06.md."""
    return pd.DataFrame({
        "station": ["JFK", "CPK", "JFK", "CPK", "LGA"],
        "date": ["2026-07-02", "2026-07-01", "2026-07-01", "2026-07-02", "2026-07-01"],
        "temp_c": [30.0, 25.0, float("nan"), 999.0, 28.0],
    })


def test_raw_readings_fixture(raw_readings):
    """Check the fixture has the columns, number of rows, and missing values you expect."""
    assert list(raw_readings.columns) == ["station", "date", "temp_c"]
    assert len(raw_readings) == 5
    assert raw_readings["temp_c"].isna().sum() == 1


# =============================================================================
# PART 3: TESTING DATAFRAMES
# =============================================================================


def test_clean_readings(raw_readings):
    """Build the expected DataFrame by hand and compare with assert_frame_equal."""
    expected = pd.DataFrame({
        "station": ["CPK", "JFK", "LGA"],
        "date": ["2026-07-01", "2026-07-02", "2026-07-01"],
        "temp_c": [25.0, 30.0, 28.0],
        "temp_f": [77.0, 86.0, 82.4],
    })

    result = clean_readings(raw_readings)

    assert_frame_equal(result, expected)
