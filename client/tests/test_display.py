"""Tests for earthquake formatting and display functions."""

from display import format_earthquake, display_earthquakes


SAMPLE_QUAKE = {
    "id": "us7000m4wl",
    "magnitude": 7.5,
    "place": "18 km SW of Suzu, Japan",
    "time": "2024-01-01 07:10 UTC",
    "longitude": 136.85,
    "latitude": 37.29,
    "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us7000m4wl"
}


# Requirement 4: Format for Display

def test_format_includes_magnitude():
    result = format_earthquake(SAMPLE_QUAKE)

    assert "7.5" in result


def test_format_includes_place():
    result = format_earthquake(SAMPLE_QUAKE)

    assert "18 km SW of Suzu, Japan" in result


def test_format_includes_time():
    result = format_earthquake(SAMPLE_QUAKE)

    assert "2024-01-01 07:10 UTC" in result


def test_format_low_magnitude():
    quake = {
        "magnitude": 0.5,
        "place": "Alaska",
        "time": "2024-01-01 07:10 UTC"
    }

    result = format_earthquake(quake)

    assert "M 0.5" in result


def test_format_missing_fields():
    quake = {
        "magnitude": None
    }

    result = format_earthquake(quake)

    assert "M Unknown" in result
    assert "Unknown location" in result
    assert "Unknown time" in result


# Requirement 5: Display a List of Earthquakes

def test_display_empty_list(capsys):
    display_earthquakes([])

    captured = capsys.readouterr()

    assert "No earthquakes found" in captured.out


def test_display_includes_count(capsys):
    display_earthquakes([SAMPLE_QUAKE])

    captured = capsys.readouterr()

    assert "Found 1 earthquake" in captured.out


def test_display_multiple_earthquakes(capsys):
    quakes = [
        SAMPLE_QUAKE,
        {
            "magnitude": 4.2,
            "place": "California",
            "time": "2024-01-29 11:52 UTC"
        }
    ]

    display_earthquakes(quakes)

    captured = capsys.readouterr()

    assert "Found 2 earthquakes" in captured.out
    assert "Japan" in captured.out
    assert "California" in captured.out


def test_display_uses_formatted_output(capsys):
    display_earthquakes([SAMPLE_QUAKE])

    captured = capsys.readouterr()

    assert format_earthquake(SAMPLE_QUAKE) in captured.out
