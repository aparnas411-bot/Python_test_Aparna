import csv
from pathlib import Path

CSV_PATH = (
    Path(__file__).resolve().parent.parent
    / "test_data"
    / "sample_data.csv"
)


def read_csv():

    print(f"CSV path: {CSV_PATH}")

    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"CSV file not found: {CSV_PATH}"
        )

    test_data = []

    with open(CSV_PATH, newline='', encoding='utf-8') as csv_file:
        reader = csv.DictReader(csv_file)

        if not reader.fieldnames:
            raise ValueError("CSV headers are missing or file is empty")

        print("CSV Headers:", reader.fieldnames)

        for row in reader:
            # Skip completely empty rows
            if all(value.strip() == '' for value in row.values()):
                continue
            test_data.append(dict(row))

    print("Total CSV records:", len(test_data))
    return test_data
