import pytest
from utils.excel_rewrite import read_excel
@pytest.fixture
    # params=read_excel(),
    # ids=lambda data: data["username"]

def test_data(request):
    return request.param