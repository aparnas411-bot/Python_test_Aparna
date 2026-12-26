from pytest_bdd import given, then, parsers
from pages.api_client import ApiClient


# ── Shared API client instance per test ──────────────────────────────────────

def get_client(api_client):
    return api_client


# ── GIVEN steps ──────────────────────────────────────────────────────────────

@given(parsers.parse('I send a GET request to retrieve user "{user_id}"'))
def get_single_user(api_client, user_id):
    api_client.get_user(user_id)


@given(parsers.parse('I send a POST request to create a user with name "{name}" and job "{job}"'))
def create_user(api_client, name, job):
    api_client.create_user(name, job)


@given(parsers.parse('I send a PUT request to update user "{user_id}" with name "{name}" and job "{job}"'))
def put_update_user(api_client, user_id, name, job):
    api_client.update_user_put(user_id, name, job)


@given(parsers.parse('I send a PATCH request to update user "{user_id}" with job "{job}"'))
def patch_update_user(api_client, user_id, job):
    api_client.update_user_patch(user_id, job)


@given(parsers.parse('I send a DELETE request to delete user "{user_id}"'))
def delete_user(api_client, user_id):
    api_client.delete_user(user_id)


@given(parsers.parse('I send a POST request to register with email "{email}" and password "{password}"'))
def register_user(api_client, email, password):
    api_client.register_user(email, password)


@given(parsers.parse('I send a POST request to login with email "{email}" and password "{password}"'))
def login_user(api_client, email, password):
    api_client.login_user(email, password)


# ── THEN steps ───────────────────────────────────────────────────────────────

@then(parsers.parse('the response status code should be "{status_code}"'))
def verify_status_code(api_client, status_code):
    api_client.assert_status_code(status_code)


@then(parsers.parse('the response field "{field}" should equal "{expected_value}"'))
def verify_field_value(api_client, field, expected_value):
    api_client.assert_field_equals(field, expected_value)


@then(parsers.parse('the response field "{field}" should exist'))
def verify_field_exists(api_client, field):
    api_client.assert_field_exists(field)


@then('the response body should be empty')
def verify_empty_body(api_client):
    api_client.assert_body_is_empty()
