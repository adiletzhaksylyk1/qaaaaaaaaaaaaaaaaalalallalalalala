Feature: API Error Handling and Validation
  As an API provider
  I want to handle invalid inputs gracefully
  So that the API remains stable and predictable

  Background:
    Given the API base URL is "https://randomuser.me/api/"

  @negative @validation
  Scenario: Invalid gender parameter defaults to mixed genders
    When I send a GET request with parameter "gender" as "invalid"
    And I request 10 users
    Then the response status code should be 200
    And the response should contain users of both genders

  @negative @boundary
  Scenario: Exceed maximum results limit
    When I send a GET request with parameter "results" as "10000"
    Then the response status code should be 200
    And the "results" array should have at most 5000 users
    And the info "results" field should be at most 5000

  @negative @validation
  Scenario: Negative results value defaults to minimum
    When I send a GET request with parameter "results" as "-5"
    Then the response status code should be 200
    And the "results" array should have at least 1 user

  @negative @validation
  Scenario: Invalid nationality code
    When I send a GET request with parameter "nat" as "xyz"
    Then the response status code should be 200
    And the response should handle invalid nationality gracefully

  @negative @validation
  Scenario: Invalid format parameter defaults to JSON
    When I send a GET request with parameter "format" as "invalid"
    Then the response status code should be 200
    And the response should be valid JSON

  @negative @methods
  Scenario: POST request is not supported
    When I send a POST request to the API
    Then the response status code should be 404 or 405

  @negative @methods
  Scenario: PUT request is not supported
    When I send a PUT request to the API
    Then the response status code should be 404 or 405

  @negative @methods
  Scenario: DELETE request is not supported
    When I send a DELETE request to the API
    Then the response status code should be 404 or 405

  @negative @fields
  Scenario: Include and exclude same field
    When I send a GET request with parameters:
      | parameter | value      |
      | inc       | name,email |
      | exc       | email      |
    Then the response status code should be 200
    And the API should handle the conflict appropriately

  @negative @validation
  Scenario: Non-numeric results parameter
    When I send a GET request with parameter "results" as "abc"
    Then the response status code should be 200
    And the "results" array should have 1 user
