"""Functions for formatting and displaying earthquake data."""


def format_earthquake(quake):
    """Format a single earthquake as a human-readable string.

    Args:
        quake: A parsed earthquake dictionary.

    Returns:
        A formatted string containing magnitude, place, and time.
    """
    magnitude = quake.get("magnitude")
    place = quake.get("place") or "Unknown location"
    time = quake.get("time") or "Unknown time"

    if magnitude is None:
        magnitude = "Unknown"

    return f"M {magnitude}  |  {place}  |  {time}"


def display_earthquakes(quakes):
    """Display a list of earthquakes in the terminal.

    Args:
        quakes: A list of parsed earthquake dictionaries.
    """
    if not quakes:
        print("No earthquakes found")
        return

    count = len(quakes)

    if count == 1:
        print("Found 1 earthquake")
    else:
        print(f"Found {count} earthquakes")

    print("-" * 80)

    for quake in quakes:
        print(format_earthquake(quake))
