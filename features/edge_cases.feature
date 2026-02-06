Feature: Edge Cases and Boundary Testing
  As a quality assurance engineer
  I want to test edge cases and boundary conditions
  So that the API behaves correctly in unusual scenarios

  Background:
    Given the API base URL is "https://randomuser.me/api/"

  @edge @boundary
  Scenario: Request minimum number of users
    When I send a GET request with parameter "results" as "1"
    Then the response status code should be 200
    And the "results" array should have exactly 1 user
    And the info "results" field should equal 1

  @edge @boundary
  Scenario: Request maximum number of users
    When I send a GET request with parameter "results" as "5000"
    Then the response status code should be 200
    And the "results" array should have exactly 5000 users
    And the info "results" field should equal 5000
    And the response time should be acceptable

  @edge @boundary
  Scenario: Request zero users
    When I send a GET request with parameter "results" as "0"
    Then the response status code should be 200
    And the API should return at least 1 user or empty array

  @edge @seed
  Scenario: Empty seed parameter
    When I send a GET request with parameter "seed" as ""
    Then the response status code should be 200
    And the response should contain random users

  @edge @seed
  Scenario: Very long seed value
    When I send a GET request with parameter "seed" as "verylongseedvalue1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    Then the response status code should be 200
    And the seed should be accepted
    And the results should be reproducible with the same seed

  @edge @seed
  Scenario: Seed with special characters
    When I send a GET request with parameter "seed" as "test@123!#$%"
    Then the response status code should be 200
    And the response should contain valid users

  @edge @nationality
  Scenario: Multiple nationalities combined
    When I send a GET request with parameters:
      | parameter | value                                  |
      | nat       | au,br,ca,ch,de,dk,es,fi,fr,gb,ie,us   |
      | results   | 20                                     |
    Then the response status code should be 200
    And all users should have nationality from the specified list

  @edge @fields
  Scenario: Exclude all optional fields
    When I send a GET request with parameters:
      | parameter | value                                       |
      | exc       | login,registered,phone,cell,id,picture     |
      | results   | 3                                          |
    Then the response status code should be 200
    And each user should have "name" field
    And each user should have "email" field
    And each user should have "gender" field
    And each user should not have "login" field
    And each user should not have "phone" field

  @edge @fields
  Scenario: Include only single field
    When I send a GET request with parameter "inc" as "email"
    Then the response status code should be 200
    And each user should have "email" field
    And each user should not have "name" field

  @edge @pagination
  Scenario: High page number with seed
    When I send a GET request with parameters:
      | parameter | value      |
      | seed      | highpage   |
      | page      | 100        |
      | results   | 10         |
    Then the response status code should be 200
    And the info "page" field should equal 100
    And the "results" array should have 10 users

  @edge @noinfo
  Scenario: Exclude info object from response
    When I send a GET request with parameter "noinfo" as ""
    Then the response status code should be 200
    And the response should not contain "info" field
    And the response should contain "results" field

  @edge @combination
  Scenario: Maximum exclusions with minimal results
    When I send a GET request with parameters:
      | parameter | value                                           |
      | results   | 1                                               |
      | exc       | login,registered,dob,phone,cell,id,picture     |
      | gender    | male                                            |
      | nat       | us                                              |
    Then the response status code should be 200
    And the "results" array should have 1 user
    And the user should be male from US
    And the user should have minimal fields

  @edge @format
  Scenario: CSV format with large dataset
    When I send a GET request with parameters:
      | parameter | value |
      | results   | 100   |
      | format    | csv   |
    Then the response status code should be 200
    And the response content type should contain "text/csv"
    And the CSV should have 100 data rows plus header

  @edge @format
  Scenario: XML format validation
    When I send a GET request with parameters:
      | parameter | value |
      | results   | 5     |
      | format    | xml   |
    Then the response status code should be 200
    And the response should be valid XML
    And the XML should contain 5 user elements

  @edge @performance
  Scenario: Large result set performance
    When I send a GET request with parameter "results" as "1000"
    Then the response status code should be 200
    And the "results" array should have 1000 users
    And the response time should be under 5 seconds

  @edge @reproducibility
  Scenario: Same seed produces identical results across calls
    When I send a GET request with parameters:
      | parameter | value       |
      | seed      | reproduce1  |
      | results   | 20          |
      | gender    | female      |
    And I save the first user's email as "email1"
    When I send a GET request with parameters:
      | parameter | value       |
      | seed      | reproduce1  |
      | results   | 20          |
      | gender    | female      |
    And I save the first user's email as "email2"
    Then "email1" should equal "email2"

  @edge @fields
  Scenario: Include all possible fields
    When I send a GET request with parameters:
      | parameter | value                                                                    |
      | inc       | gender,name,location,email,login,registered,dob,phone,cell,id,picture,nat |
    Then the response status code should be 200
    And each user should have all standard fields
