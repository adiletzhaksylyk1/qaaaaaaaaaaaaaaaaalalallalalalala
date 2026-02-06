"""
Behave Environment Configuration for Random User Generator API Testing
Hooks for before/after scenarios and features
"""

import logging
import time
from behave import fixture, use_fixture


def before_all(context):
    """
    Setup before all tests
    """
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    context.logger = logging.getLogger('RandomUser_Tests')
    context.logger.info("=" * 60)
    context.logger.info("Starting Random User Generator API Test Suite")
    context.logger.info("=" * 60)
    
    # Store test results
    context.test_results = {
        'passed': 0,
        'failed': 0,
        'skipped': 0,
        'total_duration': 0
    }
    
    # Test execution start time
    context.start_time = time.time()


def before_feature(context, feature):
    """
    Setup before each feature
    """
    context.logger.info("")
    context.logger.info("=" * 60)
    context.logger.info(f"Feature: {feature.name}")
    context.logger.info("=" * 60)
    context.feature_start_time = time.time()


def before_scenario(context, scenario):
    """
    Setup before each scenario
    """
    context.logger.info(f"\n  Scenario: {scenario.name}")
    
    # Reset for each scenario
    context.params = {}
    context.response = None
    context.saved_responses = {}
    context.saved_values = {}
    context.scenario_start_time = time.time()


def after_scenario(context, scenario):
    """
    Cleanup after each scenario
    """
    scenario_duration = time.time() - context.scenario_start_time
    
    # Log scenario result
    if scenario.status == "passed":
        context.test_results['passed'] += 1
        context.logger.info(f"    ✓ PASSED ({scenario_duration:.2f}s)")
    elif scenario.status == "failed":
        context.test_results['failed'] += 1
        context.logger.error(f"    ✗ FAILED ({scenario_duration:.2f}s)")
        
        # Log failure details
        if hasattr(context, 'response') and context.response:
            context.logger.error(f"    Response Status: {context.response.status_code}")
            try:
                context.logger.error(f"    Response Body: {context.response.text[:500]}")
            except:
                pass
    elif scenario.status == "skipped":
        context.test_results['skipped'] += 1
        context.logger.info(f"    ⊘ SKIPPED")
    
    context.test_results['total_duration'] += scenario_duration


def after_feature(context, feature):
    """
    Cleanup after each feature
    """
    feature_duration = time.time() - context.feature_start_time
    context.logger.info("")
    context.logger.info(f"Feature completed in {feature_duration:.2f}s")
    context.logger.info("=" * 60)


def after_all(context):
    """
    Cleanup after all tests
    """
    total_duration = time.time() - context.start_time
    
    context.logger.info("")
    context.logger.info("=" * 60)
    context.logger.info("TEST EXECUTION SUMMARY")
    context.logger.info("=" * 60)
    context.logger.info(f"Total Scenarios: {context.test_results['passed'] + context.test_results['failed'] + context.test_results['skipped']}")
    context.logger.info(f"  Passed:  {context.test_results['passed']}")
    context.logger.info(f"  Failed:  {context.test_results['failed']}")
    context.logger.info(f"  Skipped: {context.test_results['skipped']}")
    context.logger.info("")
    context.logger.info(f"Total Duration: {total_duration:.2f}s")
    
    # Calculate success rate
    total = context.test_results['passed'] + context.test_results['failed']
    if total > 0:
        success_rate = (context.test_results['passed'] / total) * 100
        context.logger.info(f"Success Rate: {success_rate:.1f}%")
    
    context.logger.info("=" * 60)
    
    # Exit with error code if tests failed
    if context.test_results['failed'] > 0:
        context.logger.error(f"\n  {context.test_results['failed']} test(s) failed!")
