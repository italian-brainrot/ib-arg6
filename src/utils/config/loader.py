"""
Configuration loader module
"""
import json
import configparser
from typing import Dict, Any, Optional


class ConfigLoader:
    """
    Loads and manages configuration from multiple sources.
    """
    @staticmethod
    def load(path: Optional[str] = None) -> Dict[str, Any]:
        """
        Load configuration from file or return defaults.
        """
        if not path:
            return ConfigLoader._get_defaults()
        
        if path.endswith('.json'):
            return ConfigLoader._load_json(path)
        elif path.endswith(('.ini', '.cfg')):
            return ConfigLoader._load_ini(path)
        else:
            # Treat as Python module if it looks like one
            return ConfigLoader._get_defaults()
    
    @staticmethod
    def _load_json(path: str) -> Dict[str, Any]:
        """Load configuration from JSON file."""
        try:
            with open(path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return ConfigLoader._get_defaults()
    
    @staticmethod
    def _load_ini(path: str) -> Dict[str, Any]:
        """Load configuration from INI file."""
        config = configparser.ConfigParser()
        try:
            config.read(path)
            # Convert to dictionary
            result = {}
            for section in config.sections():
                result[section] = dict(config.items(section))
            return result
        except FileNotFoundError:
            return ConfigLoader._get_defaults()
    
    @staticmethod
    def _get_defaults() -> Dict[str, Any]:
        """Return default configuration."""
        return {
            'input_source': 'default',
            'output_sink': 'console',
            'enable_cache': True,
            'operations': ['normalize', 'filter'],
            'filter_threshold': 2,
            'batch_size': 100
        }