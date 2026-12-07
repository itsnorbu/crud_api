import json
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "database.json"


def load_data() -> dict:
    with open(DB_PATH, "r") as f:
        return json.load(f)


def save_data(data: dict) -> None:
    with open(DB_PATH, "w") as f:
        json.dump(data, f, indent=2)
