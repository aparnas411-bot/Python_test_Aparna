Feature: API Testing using ReqRes

  @api @get
  Scenario: GET a single user
  Given I send a GET request to retrieve user "2"
  Then the response status code should be "200"
  And the response field "email" should equal "janet.weaver@reqres.in"
  And the response field "id" should exist

  @api @get
  Scenario: GET a user that does not exist
  Given I send a GET request to retrieve user "23"
  Then the response status code should be "404"

  @api @post
  Scenario: POST create a new user
  Given I send a POST request to create a user with name "Aparna" and job "QA Engineer"
  Then the response status code should be "201"
  And the response field "name" should equal "Aparna"
  And the response field "job" should equal "QA Engineer"
  And the response field "id" should exist
  And the response field "createdAt" should exist

  @api @put
  Scenario: PUT update a user
  Given I send a PUT request to update user "2" with name "Aparna" and job "Senior QA"
  Then the response status code should be "200"
  And the response field "name" should equal "Aparna"
  And the response field "job" should equal "Senior QA"
  And the response field "updatedAt" should exist

  @api @patch
  Scenario: PATCH update a user job
  Given I send a PATCH request to update user "2" with job "Lead QA"
  Then the response status code should be "200"
  And the response field "job" should equal "Lead QA"
  And the response field "updatedAt" should exist

  @api @delete
  Scenario: DELETE a user
  Given I send a DELETE request to delete user "2"
  Then the response status code should be "204"
  And the response body should be empty

  @api @post
  Scenario: POST register a user successfully
  Given I send a POST request to register with email "eve.holt@reqres.in" and password "pistol"
  Then the response status code should be "200"
  And the response field "token" should exist

  @api @post
  Scenario: POST login successfully
  Given I send a POST request to login with email "eve.holt@reqres.in" and password "cityslicka"
  Then the response status code should be "200"
  And the response field "token" should exist
