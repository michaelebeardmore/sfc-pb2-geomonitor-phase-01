"""GeoMonitor — Earthquake Tracker."""

import requests

from usgs_client import fetch_earthquakes

from earthquake import (
    parse_earthquake,
    filter_by_magnitude,
    filter_by_keyword
)

from display import display_earthquakes


def run():
    """Run the GeoMonitor earthquake tracking application."""

    print("GeoMonitor — Earthquake Tracker")
    print("=" * 40)

    try:
        raw_features = fetch_earthquakes(time_period="day")

    except requests.exceptions.Timeout:
        print("Error: The USGS request timed out (timeout).")
        return

    except requests.exceptions.ConnectionError:
        print("Error: Connection failed. Could not connect to the USGS.")
        return

    except requests.exceptions.HTTPError as error:
        print(f"Error: USGS HTTP request failed: {error}")
        return

    quakes = []

    for feature in raw_features:
        quake = parse_earthquake(feature)
        quakes.append(quake)

    display_earthquakes(quakes)


if __name__ == "__main__":
    run()
