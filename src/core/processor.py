"""
Core processing module
"""
import time
import threading
from typing import Any, Dict, List, Optional
from ..utils.data.transformer import DataTransformer
from ..utils.validators import validate_input
from ..monitor import monitor


class DataProcessor:
    """
    Processes data with multiple validation and transformation steps.
    """
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.transformer = DataTransformer(config)
        self._cache = {}
        self._lock = threading.Lock()

    def process(self, data: Any) -> Any:
        """
        Main processing method that applies transformations and validations.
        """
        start_time = time.perf_counter()

        if not validate_input(data):
            monitor.increment_error_count()
            raise ValueError("Invalid input data")

        # Apply transformations based on config
        transformed_data = self.transformer.transform(data)

        # Apply caching logic if enabled
        if self.config.get('enable_cache', False):
            with self._lock:
                key = hash(str(transformed_data))
                if key in self._cache:
                    monitor.log_activity('cache_hit', {'key': key})
                    result = self._cache[key]
                else:
                    result = self._apply_operations(transformed_data)
                    self._cache[key] = result
                    monitor.log_activity('cache_miss', {'key': key})
        else:
            result = self._apply_operations(transformed_data)

        processing_time = time.perf_counter() - start_time
        monitor.log_activity('data_processing_complete', {
            'input_type': type(data).__name__,
            'output_type': type(result).__name__,
            'processing_time': processing_time
        })

        return result

    def _apply_operations(self, data: Any) -> Any:
        """
        Apply configured operations to the data.
        """
        operations = self.config.get('operations', [])
        result = data

        for op in operations:
            op_start = time.perf_counter()
            if op == 'normalize':
                result = self._normalize(result)
            elif op == 'aggregate':
                result = self._aggregate(result)
            elif op == 'filter':
                result = self._filter(result)

            op_time = time.perf_counter() - op_start
            monitor.log_activity(f'operation_{op}_applied', {
                'operation': op,
                'time_taken': op_time
            })

        return result

    def _normalize(self, data: Any) -> Any:
        """Normalize the input data."""
        if isinstance(data, (list, tuple)):
            if len(data) == 0:
                return data
            # Normalize based on first element type
            if isinstance(data[0], (int, float)):
                max_val = max(data) if data else 1
                if max_val != 0:  # Avoid division by zero
                    return [x / max_val for x in data]
        return data

    def _aggregate(self, data: Any) -> Any:
        """Aggregate the input data."""
        if isinstance(data, list) and data:
            # Sum if numeric, concatenate if strings
            if all(isinstance(x, (int, float)) for x in data):
                return sum(data)
            elif all(isinstance(x, str) for x in data):
                return "".join(data)
        return data

    def _filter(self, data: Any) -> Any:
        """Filter the input data."""
        if isinstance(data, list):
            threshold = self.config.get('filter_threshold', 0)
            if all(isinstance(x, (int, float)) for x in data):
                return [x for x in data if x > threshold]
        return data