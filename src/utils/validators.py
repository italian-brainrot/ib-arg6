"""
Validation utilities
"""
from typing import Any


def validate_input(data: Any) -> bool:
    """
    Validate input data based on configurable rules.
    """
    # Basic validation - data should not be None
    if data is None:
        return False
    
    # If it's a list, validate elements
    if isinstance(data, list):
        if len(data) == 0:
            # Empty lists are valid if allowed by config
            return True
        # All elements should be of consistent type
        first_type = type(data[0])
        return all(isinstance(item, first_type) for item in data)
    
    # If it's a dict, validate structure
    if isinstance(data, dict):
        # For now, accept any dict
        return True
    
    # For other types, just check they're not None
    return True


def validate_config(config: dict) -> bool:
    """
    Validate configuration parameters.
    """
    required_keys = ['input_source', 'output_sink']
    return all(key in config for key in required_keys)