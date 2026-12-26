import pytest
from utils.excel_rewrite import read_excel
from utils.csv_reader import read_csv
from utils.json_reader import read_json

# Fixture for Excel-driven tests
@pytest.fixture
def test_data(request):
    return request.param

# Fixture for CSV-driven tests
@pytest.fixture
def csv_data(request):
    return request.param

# Fixture for JSON-driven tests
@pytest.fixture
def json_data(request):
    return request.param

