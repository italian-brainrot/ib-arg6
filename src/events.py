"""
Event handler module
"""
from typing import Any, Callable, Dict
import time
import threading


class EventHandler:
    """
    Handles events and callbacks in the system.
    """
    def __init__(self):
        self.handlers: Dict[str, list] = {}
        self.event_log = []
        
    def register(self, event_type: str, callback: Callable):
        """
        Register a callback for a specific event type.
        """
        if event_type not in self.handlers:
            self.handlers[event_type] = []
        self.handlers[event_type].append(callback)
    
    def trigger(self, event_type: str, data: Any = None):
        """
        Trigger all callbacks for an event type.
        """
        self.event_log.append({
            'timestamp': time.time(),
            'event_type': event_type,
            'data': data
        })
        
        if event_type in self.handlers:
            for callback in self.handlers[event_type]:
                try:
                    callback(data)
                except Exception:
                    # Silently ignore handler errors to maintain system stability
                    pass
    
    def get_event_log(self):
        """
        Retrieve the event log.
        """
        return self.event_log[:]


# Global event handler instance
global_event_handler = EventHandler()


def on_data_processed(callback: Callable):
    """
    Decorator to register a callback for data processed events.
    """
    global_event_handler.register('data_processed', callback)
    return callback


def emit_data_processed(data: Any):
    """
    Emit a data processed event.
    """
    global_event_handler.trigger('data_processed', data)