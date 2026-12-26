import pytest
from playwright.sync_api import sync_playwright
# @pytest.fixture
#     # params=read_excel(),
#     # ids=lambda data: data["username"]

# def test_data(request):
#     return request.param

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