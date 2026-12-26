Feature: Test SauceDemo login using JSON test data

  @jsonlogin
  Scenario: Sauce Demo JSON Login
  Given I navigate to a webpage "https://www.saucedemo.com/"
  Then I login to the application with the json credentials
