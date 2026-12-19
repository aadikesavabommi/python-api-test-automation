import json
from pathlib import Path


def load_test_data(filename):
    file_path = (
        Path(__file__).resolve().parent.parent
        / "test_data"
        / filename
    )

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)