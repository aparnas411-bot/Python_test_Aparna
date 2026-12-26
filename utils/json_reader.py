import json
from pathlib import Path

JSON_PATH = (
    Path(__file__).resolve().parent.parent
    / "test_data"
    / "sample_data.json"
)


def read_json():

    print(f"JSON path: {JSON_PATH}")

    if not JSON_PATH.exists():
        raise FileNotFoundError(
            f"JSON file not found: {JSON_PATH}"
        )

    with open(JSON_PATH, encoding='utf-8') as json_file:
        data = json.load(json_file)

    if not isinstance(data, list):
        raise ValueError(
            "JSON file must contain a list of records e.g. [{...}, {...}]"
        )

    if len(data) == 0:
        raise ValueError("JSON file contains no records")

    # Validate that every record is a non-empty dict
    test_data = [
        record for record in data
        if isinstance(record, dict) and any(v for v in record.values())
    ]

    print("Total JSON records:", len(test_data))
    return test_data
