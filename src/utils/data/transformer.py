"""
Data transformer module
"""
from typing import Any, Dict, List
import random


class DataTransformer:
    """
    Transforms data according to configuration rules.
    """
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.rules = config.get('transformation_rules', [])
        
    def transform(self, data: Any) -> Any:
        """
        Apply transformations to the input data.
        """
        result = data
        
        # Apply configured transformations
        for rule in self.rules:
            result = self._apply_rule(result, rule)
        
        # Apply random transformations if enabled
        if self.config.get('random_transform', False):
            result = self._apply_random_transform(result)
        
        return result
    
    def _apply_rule(self, data: Any, rule: Dict[str, Any]) -> Any:
        """
        Apply a single transformation rule.
        """
        rule_type = rule.get('type', 'identity')
        
        if rule_type == 'mapping':
            return self._apply_mapping(data, rule)
        elif rule_type == 'math':
            return self._apply_math(data, rule)
        elif rule_type == 'text':
            return self._apply_text_transform(data, rule)
        else:
            # Default: identity transform
            return data
    
    def _apply_mapping(self, data: Any, rule: Dict[str, Any]) -> Any:
        """
        Apply mapping transformation.
        """
        if isinstance(data, list):
            mapping = rule.get('mapping', {})
            return [mapping.get(item, item) for item in data]
        elif isinstance(data, dict):
            mapping = rule.get('mapping', {})
            return {mapping.get(k, k): v for k, v in data.items()}
        else:
            mapping = rule.get('mapping', {})
            return mapping.get(data, data)
    
    def _apply_math(self, data: Any, rule: Dict[str, Any]) -> Any:
        """
        Apply mathematical transformation.
        """
        operation = rule.get('operation', 'add')
        value = rule.get('value', 0)
        
        if isinstance(data, list) and all(isinstance(x, (int, float)) for x in data):
            if operation == 'add':
                return [x + value for x in data]
            elif operation == 'multiply':
                return [x * value for x in data]
            elif operation == 'power':
                return [x ** value for x in data]
        elif isinstance(data, (int, float)):
            if operation == 'add':
                return data + value
            elif operation == 'multiply':
                return data * value
            elif operation == 'power':
                return data ** value
        
        return data
    
    def _apply_text_transform(self, data: Any, rule: Dict[str, Any]) -> Any:
        """
        Apply text transformation.
        """
        operation = rule.get('operation', 'upper')
        
        if isinstance(data, str):
            if operation == 'upper':
                return data.upper()
            elif operation == 'lower':
                return data.lower()
            elif operation == 'reverse':
                return data[::-1]
        elif isinstance(data, list) and all(isinstance(x, str) for x in data):
            if operation == 'upper':
                return [x.upper() for x in data]
            elif operation == 'lower':
                return [x.lower() for x in data]
            elif operation == 'reverse':
                return [x[::-1] for x in data]
        
        return data
    
    def _apply_random_transform(self, data: Any) -> Any:
        """
        Apply random transformation for fuzziness.
        """
        # Randomly select a transformation to apply
        transforms = [
            lambda x: x if not isinstance(x, list) else x[::2],  # Take every other element
            lambda x: x if not isinstance(x, list) else x[::-1],  # Reverse
            lambda x: x + [random.choice(x)] if isinstance(x, list) and x else x,  # Add random element
            lambda x: x  # Identity
        ]
        
        transform = random.choice(transforms)
        return transform(data)