import pytest
from playwright.sync_api import sync_playwright
from utils.excel_rewrite import read_excel
from utils.csv_reader import read_csv
from utils.json_reader import read_json
from pages.api_client import ApiClient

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

@pytest.fixture(scope="session")
def api_context():

    with sync_playwright() as p:

        request = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com",
            extra_http_headers={
                "Content-Type": "application/json",
                "Accept": "application/json"
            }
        )

        yield request

        request.dispose()
