import pytest
from utils.excel_rewrite import read_excel

@pytest.fixture
def test_data(request):
    return request.param
