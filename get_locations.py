from pathlib import Path
import time

import pandas as pd
from geopy.geocoders import Nominatim


# Project paths

BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"

THEATER_PATH = DATASET_DIR / "booknow_theaters.csv"
OUTPUT_PATH = DATASET_DIR / "theater_locations.csv"


# Load theaters

theaters = pd.read_csv(THEATER_PATH)


# Geocoder

geolocator = Nominatim(
    user_agent="cinema-audience-forecasting"
)


def get_location(latitude, longitude):

    try:
        location = geolocator.reverse(
            (latitude, longitude),
            exactly_one=True,
            language="en",
        )

        if location is None:
            return "Location unavailable"

        address = location.raw.get("address", {})

        city = (
            address.get("city")
            or address.get("town")
            or address.get("municipality")
            or address.get("village")
        )

        state = address.get("state")

        if city and state:
            return f"{city}, {state}"

        if city:
            return city

        if state:
            return state

        return location.address

    except Exception:
        return "Location unavailable"


# Get location names

location_names = []

for _, row in theaters.iterrows():

    name = get_location(
        row["latitude"],
        row["longitude"],
    )

    location_names.append(name)

    print(
        row["book_theater_id"],
        "->",
        name,
    )

    # Respect the geocoding service

    time.sleep(1)


theaters["location_name"] = location_names


# Save result

theaters.to_csv(
    OUTPUT_PATH,
    index=False,
)

print()
print("Saved:", OUTPUT_PATH)