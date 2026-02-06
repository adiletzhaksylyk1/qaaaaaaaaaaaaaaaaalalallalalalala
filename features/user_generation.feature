Feature: Random User Generation
  As an API consumer
  I want to generate random user data
  So that I can use it for testing and development purposes

  Background:
    Given the API base URL is "https://randomuser.me/api/"

  @positive @smoke
  Scenario: Generate a single random user with default settings
    When I send a GET request to the API
    Then the response status code should be 200
    And the response should contain "results" field
    And the response should contain "info" field
    And the "results" array should have 1 user
    And each user should have "gender" field
    And each user should have "name" field
    And each user should have "email" field
    And each user should have "location" field

  @positive
  Scenario: Generate multiple random users
    When I send a GET request with parameter "results" as "10"
    Then the response status code should be 200
    And the "results" array should have 10 users
    And the info "results" field should equal 10

  @positive @gender
  Scenario: Generate only male users
    When I send a GET request with parameter "gender" as "male"
    And I request 5 users
    Then the response status code should be 200
    And all users should have gender "male"

  @positive @gender
  Scenario: Generate only female users
    When I send a GET request with parameter "gender" as "female"
    And I request 5 users
    Then the response status code should be 200
    And all users should have gender "female"

  @positive @nationality
  Scenario: Generate users from specific nationality
    When I send a GET request with parameter "nat" as "us"
    And I request 3 users
    Then the response status code should be 200
    And all users should have nationality "US"

  @positive @nationality
  Scenario: Generate users from multiple nationalities
    When I send a GET request with parameter "nat" as "us,gb,fr"
    And I request 10 users
    Then the response status code should be 200
    And all users should have nationality from "US,GB,FR"

  @positive @seed
  Scenario: Generate reproducible results with seed
    When I send a GET request with parameter "seed" as "test123"
    And I save the response as "first_response"
    When I send a GET request with parameter "seed" as "test123"
    And I save the response as "second_response"
    Then the response status code should be 200
    And "first_response" should equal "second_response"
    And the info "seed" field should equal "test123"

  @positive @pagination
  Scenario: Get specific page with pagination
    When I send a GET request with parameters:
      | parameter | value    |
      | seed      | pagetest |
      | page      | 2        |
      | results   | 10       |
    Then the response status code should be 200
    And the info "page" field should equal 2
    And the "results" array should have 10 users

  @positive @fields
  Scenario: Include only specific fields
    When I send a GET request with parameter "inc" as "name,email,phone"
    Then the response status code should be 200
    And each user should have "name" field
    And each user should have "email" field
    And each user should have "phone" field
    And each user should not have "location" field
    And each user should not have "login" field

  @positive @fields
  Scenario: Exclude specific fields
    When I send a GET request with parameter "exc" as "login,registered"
    Then the response status code should be 200
    And each user should not have "login" field
    And each user should not have "registered" field
    And each user should have "name" field
    And each user should have "email" field

  @positive @format
  Scenario: Request XML format response
    When I send a GET request with parameter "format" as "xml"
    Then the response status code should be 200
    And the response content type should be "application/xml"

  @positive @format
  Scenario: Request CSV format response
    When I send a GET request with parameter "format" as "csv"
    Then the response status code should be 200
    And the response content type should contain "text/csv"

  @positive @complex
  Scenario: Complex query with multiple filters
    When I send a GET request with parameters:
      | parameter | value       |
      | results   | 5           |
      | gender    | female      |
      | nat       | us          |
      | seed      | complex123  |
      | inc       | name,email  |
    Then the response status code should be 200
    And the "results" array should have 5 users
    And all users should have gender "female"
    And all users should have nationality "US"
    And each user should have "name" field
    And each user should have "email" field
    And each user should not have "phone" field

  @positive
  Scenario Outline: Generate different numbers of users
    When I send a GET request with parameter "results" as "<count>"
    Then the response status code should be 200
    And the "results" array should have <count> users
    And the info "results" field should equal <count>

    Examples:
      | count |
      | 1     |
      | 5     |
      | 10    |
      | 25    |
      | 50    |
