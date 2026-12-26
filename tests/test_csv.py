from pytest_bdd import scenario
from steps.browser_actions_steps import *
from steps.saucedemo_steps import *
from utils.csv_reader import read_csv
import pytest

@pytest.mark.parametrize(
    "csv_data",
    read_csv(),
    indirect=True,
    ids=lambda data: data["username"],
)
@scenario("../feature/saucedemo_csv.feature", "Sauce Demo CSV Login")
def test_saucedemo_csv(csv_data):
    pass
