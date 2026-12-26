from pytest_bdd import scenario
from steps.browser_actions_steps import *
from steps.saucedemo_steps import *
from utils.json_reader import read_json
import pytest

@pytest.mark.parametrize(
    "json_data",
    read_json(),
    indirect=True,
    ids=lambda data: data["username"],
)
@scenario("../feature/saucedemo_json.feature", "Sauce Demo JSON Login")
def test_saucedemo_json(json_data):
    pass
