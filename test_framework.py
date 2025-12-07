"""
Test suite for the framework
"""
import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from src import run_system, create_system, get_system_metrics, get_event_log
from src.utils.validators import validate_input, validate_config


def test_basic_functionality():
    """Test basic system functionality."""
    print("Testing basic functionality...")
    
    # Test 1: Default system run
    result = run_system()
    assert result is not None, "Result should not be None"
    print("  ✓ Default system run works")
    
    # Test 2: System with custom config
    system = create_system()
    system.config.update({
        'input_source': 'default',
        'output_sink': 'console',
        'operations': ['normalize']
    })
    result = system.execute()
    assert result is not None, "Result should not be None with custom config"
    print("  ✓ System with custom config works")


def test_validators():
    """Test validation functions."""
    print("\nTesting validators...")
    
    # Test input validation
    assert validate_input([1, 2, 3]) == True, "Valid list should pass validation"
    assert validate_input([]) == True, "Empty list should pass validation"
    assert validate_input(None) == False, "None should fail validation"
    assert validate_input([1, 'a']) == False, "Mixed type list should fail validation"
    print("  ✓ Input validation works")
    
    # Test config validation
    assert validate_config({'input_source': 'test', 'output_sink': 'test'}) == True
    assert validate_config({'input_source': 'test'}) == False
    print("  ✓ Config validation works")


def test_metrics_and_logging():
    """Test metrics and logging functionality."""
    print("\nTesting metrics and logging...")
    
    # Run system to generate metrics
    run_system()
    
    # Check metrics
    metrics = get_system_metrics()
    assert 'requests' in metrics, "Metrics should contain requests count"
    assert 'errors' in metrics, "Metrics should contain errors count"
    print("  ✓ Metrics collection works")
    
    # Check event log
    events = get_event_log()
    assert len(events) > 0, "Event log should contain events"
    print("  ✓ Event logging works")


def test_complex_configurations():
    """Test complex configurations."""
    print("\nTesting complex configurations...")
    
    # Complex transformation config
    complex_config = {
        'input_source': 'default',
        'output_sink': 'console',
        'enable_cache': True,
        'operations': ['normalize', 'aggregate'],
        'transformation_rules': [
            {
                'type': 'math',
                'operation': 'multiply',
                'value': 5
            },
            {
                'type': 'mapping',
                'mapping': {5: 'five', 10: 'ten', 15: 'fifteen'}
            }
        ]
    }
    
    system = create_system()
    system.config.update(complex_config)
    result = system.execute()
    assert result is not None, "Complex config should produce result"
    print("  ✓ Complex configurations work")


if __name__ == "__main__":
    print("Running tests for the framework...\n")
    
    try:
        test_basic_functionality()
        test_validators()
        test_metrics_and_logging()
        test_complex_configurations()
        
        print("\n✓ All tests passed!")
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)