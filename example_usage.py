"""
Example usage of the framework
"""
from src import run_system, create_system, get_system_metrics, get_event_log


# Example 1: Using default configuration
print("Example 1: Default configuration")
result1 = run_system()
print(f"Result: {result1}\n")


# Example 2: Using custom configuration
custom_config = {
    'input_source': 'default',
    'output_sink': 'console',
    'operations': ['normalize', 'aggregate'],
    'filter_threshold': 1,
    'transformation_rules': [
        {
            'type': 'math',
            'operation': 'multiply',
            'value': 2
        }
    ]
}

print("Example 2: Custom configuration")
# Manually create system with custom config
system = create_system()
# Override config for this example
system.config.update(custom_config)
result2 = system.execute()
print(f"Result: {result2}\n")


# Example 3: More complex transformations
complex_config = {
    'input_source': 'default',
    'output_sink': 'console',
    'enable_cache': True,
    'operations': ['normalize'],
    'transformation_rules': [
        {
            'type': 'mapping',
            'mapping': {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five'}
        },
        {
            'type': 'text',
            'operation': 'upper'
        }
    ],
    'random_transform': True
}

print("Example 3: Complex transformations")
system3 = create_system()
system3.config.update(complex_config)
result3 = system3.execute()
print(f"Result: {result3}\n")


# Example 4: Show system metrics and event log
print("Example 4: System metrics")
metrics = get_system_metrics()
print(f"Metrics: {metrics}\n")

print("Example 5: Event log")
event_log = get_event_log()
print(f"Event log ({len(event_log)} events):")
for i, event in enumerate(event_log[-3:], 1):  # Show last 3 events
    print(f"  {i}. {event['event_type']} at {event['timestamp']}")
print()


# Example 5: Using event handlers
from src import on_data_processed

@on_data_processed
def custom_handler(data):
    print(f"Custom handler triggered with data: {str(data)[:50]}...")

print("Example 6: With event handler")
system4 = create_system()
system4.config.update({
    'input_source': 'default',
    'output_sink': 'console',
    'operations': ['filter'],
    'filter_threshold': 3
})
result4 = system4.execute()
print(f"Result: {result4}\n")