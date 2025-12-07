"""
Logging and monitoring module
"""
import time
import json
from datetime import datetime
from typing import Any, Dict, List
from .events import emit_data_processed


class SystemMonitor:
    """
    Monitors system performance and logs activities.
    """
    def __init__(self):
        self.metrics = {
            'start_time': time.time(),
            'requests': 0,
            'errors': 0,
            'processing_times': []
        }
        self.logs = []
    
    def log_activity(self, activity: str, details: Dict[str, Any] = None):
        """
        Log an activity with timestamp.
        """
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'activity': activity,
            'details': details or {}
        }
        self.logs.append(log_entry)
        
        # Emit event for processed data if applicable
        if activity == 'data_processed':
            emit_data_processed(details)
    
    def record_processing_time(self, processing_time: float):
        """
        Record data processing time for metrics.
        """
        self.metrics['processing_times'].append(processing_time)
        self.metrics['requests'] += 1
    
    def increment_error_count(self):
        """
        Increment error counter.
        """
        self.metrics['errors'] += 1
    
    def get_metrics(self) -> Dict[str, Any]:
        """
        Get current system metrics.
        """
        processing_times = self.metrics['processing_times']
        avg_processing_time = sum(processing_times) / len(processing_times) if processing_times else 0
        
        return {
            **self.metrics,
            'uptime': time.time() - self.metrics['start_time'],
            'avg_processing_time': avg_processing_time
        }
    
    def export_logs(self) -> str:
        """
        Export logs as JSON string.
        """
        return json.dumps(self.logs, indent=2)


# Global monitor instance
monitor = SystemMonitor()