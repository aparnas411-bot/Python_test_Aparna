Feature: Test SauceDemo login using CSV test data

  @csvlogin
  Scenario: Sauce Demo CSV Login
  Given I navigate to a webpage "https://www.saucedemo.com/"
  Then I login to the application with the csv credentials
