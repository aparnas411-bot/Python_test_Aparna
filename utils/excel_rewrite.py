from openpyxl import load_workbook
from pathlib import Path
EXCEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "test_data"
    / "sample_data.xlsx"
)
def read_excel():
    workbook = load_workbook(
        EXCEL_PATH,
        data_only=True,
        read_only=True
    )
    print("Available sheets",workbook.sheetnames)
    sheet=workbook.active
    # sheet = workbook[sheet_name]
    headers = [
        cell.value for cell in sheet[1]
    ]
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
    return test_data