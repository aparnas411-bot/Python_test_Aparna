from pytest_bdd import given, then,when,scenarios, parsers
from pages.post_api import PostAPI
# scenarios("../feature/api_test.feature")

@given ('prepare the API client',target_fixture="prepareapiclient")
def prepareapiclient(api_context):
    return PostAPI(api_context)

@when (parsers.parse('GET request for post ID {id:d} with API "{testurl}"'))
def getrequestforpostID(prepareapiclient):
    prepareapiclient.get_call(id,testurl)

@then ('Check for the data')
def validateresponsedata(prepareapiclient):
    response_data = prepareapiclient.response.json()
    assert response_data["userId"]==1  
    assert response_data["id"]==1
    assert response_data["title"]== "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
    print(response_data)