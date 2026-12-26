from pytest_bdd import given, then,when,scenarios, parsers
from pages.post_api import PostAPI
# scenarios("../feature/api_test.feature")

@given ('prepare the API client')
def prepareapiclient(api_context):
    return PostAPI(api_context)

@when ('GET request for post ID 1')
def getrequestforpostID(prepareapiclient):
    prepareapiclient.get_call(1)