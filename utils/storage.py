import json
import os

DATA_FILE = "data/database.json"


def load_data():
    """Load data from JSON file."""

    try:
        if not os.path.exists(DATA_FILE):
            return {"users": []}

        with open(DATA_FILE, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return {"users": []}


def save_data(data):
    """Save data to JSON."""

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)