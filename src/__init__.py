"""
Main entry point for the system.

This module provides the primary interface for the framework.
"""
from .core.processor import DataProcessor
from .core.manager import Manager
from .utils.config.loader import ConfigLoader
from .utils.data.transformer import DataTransformer
from .events import global_event_handler, on_data_processed
from .monitor import monitor


def create_system(config_path=None):
    """
    Create and initialize the system with optional configuration.
    """
    config = ConfigLoader.load(config_path) if config_path else {}
    processor = DataProcessor(config)
    transformer = DataTransformer(config)
    manager = Manager(processor, transformer, config)

    # Register system components with the monitor
    monitor.log_activity('system_initialized', {
        'config_keys': list(config.keys()),
        'processor_type': type(processor).__name__,
        'transformer_type': type(transformer).__name__
    })

    return manager


def run_system(config_path=None):
    """
    Initialize and run the system
    """
    import time

    start_time = time.time()
    system = create_system(config_path)
    result = system.execute()

    # Record processing time and log the activity
    processing_time = time.time() - start_time
    monitor.record_processing_time(processing_time)
    monitor.log_activity('data_processed', {
        'result_type': type(result).__name__,
        'processing_time': processing_time,
        'result_summary': str(result)[:100]  # First 100 chars
    })

    return result


def get_system_metrics():
    """
    Get current system metrics.
    """
    return monitor.get_metrics()


def get_event_log():
    """
    Get the system event log.
    """
    return global_event_handler.get_event_log()


__all__ = ['create_system', 'run_system', 'DataProcessor', 'Manager',
           'get_system_metrics', 'get_event_log', 'on_data_processed']