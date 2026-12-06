
from openpyxl import load_workbook
from pathlib import Path

EXCEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "test_data"
    / "sample_data.xlsx"
)


def read_excel():

    print(f"Excel path: {EXCEL_PATH}")

    if not EXCEL_PATH.exists():
        raise FileNotFoundError(
            f"Excel file not found: {EXCEL_PATH}"
        )

    workbook = load_workbook(
        EXCEL_PATH,
        data_only=True,
        read_only=True
    )

    print("Available sheets:", workbook.sheetnames)

    sheet = workbook.active

    headers = [
        cell.value for cell in sheet[1]
    ]

    if not headers or any(h is None for h in headers):
        raise ValueError("Excel headers are missing or invalid")

    test_data = []

    for row in sheet.iter_rows(
        min_row=2,
        values_only=True
    ):
        if all(value is None for value in row):
            continue

        record = dict(zip(headers, row))
        test_data.append(record)

    workbook.close()

    print("Total Excel records:", len(test_data))
    return test_data
