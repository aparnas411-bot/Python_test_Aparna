import pytest
@pytest.fixture
    # params=read_excel(),
    # ids=lambda data: data["username"]

def test_data(request):
    return request.param