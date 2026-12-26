Feature: API testing - GET
Background:
Given prepare the API client

@get_apitest
Scenario: Get Call
When GET request for post ID 1 with API "posts"
Then Check for the data
