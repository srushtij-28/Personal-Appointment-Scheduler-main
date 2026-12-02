import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
APPOINTMENTS_FILE = DATA_DIR / "appointments.json"


def initialize_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not APPOINTMENTS_FILE.exists():
        save_appointments([])


def load_appointments():
    initialize_storage()

    try:
        with APPOINTMENTS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Appointment data must be a list.")

        return data

    except (json.JSONDecodeError, OSError, ValueError):
        print("Warning: Could not read appointment data.")
        return []


def save_appointments(appointments):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    temporary_file = APPOINTMENTS_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(appointments, file, indent=4)

    temporary_file.replace(APPOINTMENTS_FILE)
