"""JSON persistence layer for student records."""
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "students.json"


def load_data():
    """Load records. A missing file is treated as an empty database."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        save_data([])
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            records = json.load(file)
        if not isinstance(records, list):
            raise ValueError("The student data file must contain a list.")
        return records
    except json.JSONDecodeError as error:
        raise ValueError("Student data file contains invalid JSON.") from error


def save_data(records):
    """Write all records safely to the JSON data file."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary = DATA_FILE.with_suffix(".tmp")
    with temporary.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)
    temporary.replace(DATA_FILE)
