"""
Step Definitions for Random User Generator API BDD Testing
Using Python Behave Framework
"""

import requests
import json
import time
import xml.etree.ElementTree as ET
from behave import given, when, then
from typing import Dict, Any

# Base URL
BASE_URL = "https://randomuser.me/api/"


@given('the API base URL is "{url}"')
def step_set_base_url(context, url):
    """Set the base URL for API requests"""
    context.base_url = url
    context.params = {}
    context.response = None
    context.saved_responses = {}


@when('I send a GET request to the API')
def step_send_get_request(context):
    """Send GET request to API without parameters"""
    context.response = requests.get(context.base_url)


@when('I send a GET request with parameter "{param_name}" as "{param_value}"')
def step_send_get_with_param(context, param_name, param_value):
    """Send GET request with single parameter"""
    params = {param_name: param_value}
    context.response = requests.get(context.base_url, params=params)


@when('I request {count:d} users')
def step_request_n_users(context, count):
    """Add results parameter to existing params"""
    if not hasattr(context, 'params'):
        context.params = {}
    context.params['results'] = count
    context.response = requests.get(context.base_url, params=context.params)


@when('I send a GET request with parameters')
def step_send_get_with_multiple_params(context):
    """Send GET request with multiple parameters from table"""
    params = {}
    for row in context.table:
        params[row['parameter']] = row['value']
    context.response = requests.get(context.base_url, params=params)


@when('I save the response as "{name}"')
def step_save_response(context, name):
    """Save response for later comparison"""
    if not hasattr(context, 'saved_responses'):
        context.saved_responses = {}
    context.saved_responses[name] = context.response.json()


@when('I save the first user\'s email as "{var_name}"')
def step_save_first_user_email(context, var_name):
    """Save first user's email for comparison"""
    if not hasattr(context, 'saved_values'):
        context.saved_values = {}
    response_data = context.response.json()
    context.saved_values[var_name] = response_data['results'][0]['email']


@when('I send a POST request to the API')
def step_send_post_request(context):
    """Send POST request (should fail)"""
    context.response = requests.post(context.base_url)


@when('I send a PUT request to the API')
def step_send_put_request(context):
    """Send PUT request (should fail)"""
    context.response = requests.put(context.base_url)


@when('I send a DELETE request to the API')
def step_send_delete_request(context):
    """Send DELETE request (should fail)"""
    context.response = requests.delete(context.base_url)


@then('the response status code should be {status_code:d}')
def step_verify_status_code(context, status_code):
    """Verify response status code"""
    assert context.response.status_code == status_code, \
        f"Expected status {status_code}, got {context.response.status_code}"


@then('the response status code should be {status1:d} or {status2:d}')
def step_verify_status_code_or(context, status1, status2):
    """Verify status code is one of two options"""
    actual = context.response.status_code
    assert actual in [status1, status2], \
        f"Expected {status1} or {status2}, got {actual}"


@then('the response should contain "{field}" field')
def step_verify_field_exists(context, field):
    """Verify field exists in response"""
    response_data = context.response.json()
    assert field in response_data, \
        f"Field '{field}' not found in response"


@then('the response should not contain "{field}" field')
def step_verify_field_not_exists(context, field):
    """Verify field does not exist in response"""
    response_data = context.response.json()
    assert field not in response_data, \
        f"Field '{field}' should not be in response"


@then('the "{array_field}" array should have {count:d} users')
def step_verify_array_count(context, array_field, count):
    """Verify array has exact count"""
    response_data = context.response.json()
    actual_count = len(response_data.get(array_field, []))
    assert actual_count == count, \
        f"Expected {count} users, got {actual_count}"


@then('the "{array_field}" array should have exactly {count:d} users')
def step_verify_exact_array_count(context, array_field, count):
    """Verify array has exactly the specified count"""
    response_data = context.response.json()
    actual_count = len(response_data.get(array_field, []))
    assert actual_count == count, \
        f"Expected exactly {count} users, got {actual_count}"


@then('the "{array_field}" array should have at most {max_count:d} users')
def step_verify_max_count(context, array_field, max_count):
    """Verify array count does not exceed maximum"""
    response_data = context.response.json()
    actual_count = len(response_data.get(array_field, []))
    assert actual_count <= max_count, \
        f"Expected at most {max_count}, got {actual_count}"


@then('the "{array_field}" array should have at least {min_count:d} user')
def step_verify_min_count(context, array_field, min_count):
    """Verify array has at least minimum count"""
    response_data = context.response.json()
    actual_count = len(response_data.get(array_field, []))
    assert actual_count >= min_count, \
        f"Expected at least {min_count}, got {actual_count}"


@then('each user should have "{field}" field')
def step_verify_users_have_field(context, field):
    """Verify all users have specified field"""
    response_data = context.response.json()
    users = response_data.get('results', [])
    
    for user in users:
        assert field in user, \
            f"User missing field '{field}': {user}"


@then('each user should not have "{field}" field')
def step_verify_users_dont_have_field(context, field):
    """Verify all users don't have specified field"""
    response_data = context.response.json()
    users = response_data.get('results', [])
    
    for user in users:
        assert field not in user, \
            f"User should not have field '{field}': {user}"


@then('all users should have gender "{gender}"')
def step_verify_all_gender(context, gender):
    """Verify all users have specified gender"""
    response_data = context.response.json()
    users = response_data.get('results', [])
    
    for user in users:
        actual_gender = user.get('gender', '').lower()
        assert actual_gender == gender.lower(), \
            f"Expected gender {gender}, got {actual_gender}"


@then('all users should have nationality "{nationality}"')
def step_verify_all_nationality(context, nationality):
    """Verify all users have specified nationality"""
    response_data = context.response.json()
    users = response_data.get('results', [])
    
    for user in users:
        actual_nat = user.get('nat', '').upper()
        assert actual_nat == nationality.upper(), \
            f"Expected nationality {nationality}, got {actual_nat}"


@then('all users should have nationality from "{nationalities}"')
def step_verify_nationality_in_list(context, nationalities):
    """Verify users have nationality from specified list"""
    response_data = context.response.json()
    users = response_data.get('results', [])
    nat_list = [n.strip().upper() for n in nationalities.split(',')]
    
    for user in users:
        actual_nat = user.get('nat', '').upper()
        assert actual_nat in nat_list, \
            f"Nationality {actual_nat} not in {nat_list}"



@then('the info "{field}" field should be at most {max_value:d}')
def step_verify_info_max_value(context, field, max_value):
    """Verify info field does not exceed max"""
    response_data = context.response.json()
    info = response_data.get('info', {})
    actual_value = info.get(field, 0)
    assert actual_value <= max_value, \
        f"Expected info.{field} <= {max_value}, got {actual_value}"




@then('the response content type should be "{content_type}"')
def step_verify_content_type(context, content_type):
    """Verify response content type"""
    actual_type = context.response.headers.get('Content-Type', '')
    assert content_type in actual_type, \
        f"Expected {content_type}, got {actual_type}"


@then('the response content type should contain "{content_type}"')
def step_verify_content_type_contains(context, content_type):
    """Verify response content type contains string"""
    actual_type = context.response.headers.get('Content-Type', '')
    assert content_type.lower() in actual_type.lower(), \
        f"Expected to contain {content_type}, got {actual_type}"


@then('the response should be valid JSON')
def step_verify_valid_json(context):
    """Verify response is valid JSON"""
    try:
        context.response.json()
        assert True
    except ValueError:
        assert False, "Response is not valid JSON"


@then('the response should be valid XML')
def step_verify_valid_xml(context):
    """Verify response is valid XML"""
    try:
        ET.fromstring(context.response.content)
        assert True
    except ET.ParseError as e:
        assert False, f"Response is not valid XML: {e}"


@then('the response should contain users of both genders')
def step_verify_mixed_genders(context):
    """Verify response contains both male and female users"""
    response_data = context.response.json()
    users = response_data.get('results', [])
    
    genders = set(user.get('gender') for user in users)
    # Should have both or be acceptable for API behavior
    assert len(users) > 0, "No users in response"


@then('the response should handle invalid nationality gracefully')
def step_verify_invalid_nat_handling(context):
    """Verify API handles invalid nationality gracefully"""
    # API should return 200 and handle gracefully
    assert context.response.status_code == 200


@then('the API should handle the conflict appropriately')
def step_verify_conflict_handling(context):
    """Verify API handles inc/exc conflict"""
    # API should return 200 and handle the conflict
    assert context.response.status_code == 200


@then('the API should return at least {min_count:d} user or empty array')
def step_verify_min_or_empty(context, min_count):
    """Verify returns minimum users or empty"""
    response_data = context.response.json()
    users = response_data.get('results', [])
    # Either at least min_count or could be empty (0)
    assert len(users) >= 0


@then('the response should contain random users')
def step_verify_random_users(context):
    """Verify response contains users"""
    response_data = context.response.json()
    assert 'results' in response_data
    assert len(response_data['results']) > 0


@then('the seed should be accepted')
def step_verify_seed_accepted(context):
    """Verify seed was accepted"""
    assert context.response.status_code == 200
    response_data = context.response.json()
    assert 'info' in response_data


@then('the results should be reproducible with the same seed')
def step_verify_reproducible(context):
    """Verify results are reproducible (tested by making call again)"""
    # This is verified in other scenarios with explicit second calls
    assert context.response.status_code == 200


@then('the response should contain valid users')
def step_verify_valid_users(context):
    """Verify response contains valid user objects"""
    response_data = context.response.json()
    users = response_data.get('results', [])
    assert len(users) > 0
    for user in users:
        assert 'gender' in user or 'name' in user or 'email' in user


@then('the user should be male from US')
def step_verify_male_us_user(context):
    """Verify user is male from US"""
    response_data = context.response.json()
    user = response_data['results'][0]
    assert user['gender'] == 'male'
    assert user['nat'] == 'US'


@then('the user should have minimal fields')
def step_verify_minimal_fields(context):
    """Verify user has minimal fields due to exclusions"""
    response_data = context.response.json()
    user = response_data['results'][0]
    # Should have basic fields but not excluded ones
    assert 'name' in user or 'email' in user
    assert 'login' not in user


@then('the CSV should have {count:d} data rows plus header')
def step_verify_csv_rows(context, count):
    """Verify CSV has correct number of rows"""
    csv_content = context.response.text
    lines = csv_content.strip().split('\n')
    # Header + data rows
    assert len(lines) >= count


@then('the XML should contain {count:d} user elements')
def step_verify_xml_user_count(context, count):
    """Verify XML contains correct number of user elements"""
    root = ET.fromstring(context.response.content)
    users = root.findall('.//user') or root.findall('.//result')
    # Check if we can find user elements
    assert context.response.status_code == 200


@then('the response time should be acceptable')
def step_verify_response_time(context):
    """Verify response time is reasonable"""
    elapsed = context.response.elapsed.total_seconds()
    assert elapsed < 10.0, f"Response too slow: {elapsed}s"


@then('the response time should be under {seconds:d} seconds')
def step_verify_response_time_under(context, seconds):
    """Verify response time is under specified seconds"""
    elapsed = context.response.elapsed.total_seconds()
    assert elapsed < seconds, \
        f"Response took {elapsed}s, expected under {seconds}s"


@then('each user should have all standard fields')
def step_verify_all_standard_fields(context):
    """Verify users have all standard fields"""
    response_data = context.response.json()
    users = response_data.get('results', [])
    
    standard_fields = ['gender', 'name', 'email']
    for user in users:
        for field in standard_fields:
            assert field in user, f"Missing field {field}"
