# ==========================================
# EXAMPLE 4: TIMING DECORATOR
# ==========================================

"""
Practical Decorator Example - Timing:
  - Measures how long a function takes to execute
  - Shows performance metrics
  - Useful for optimization
"""

import time
from functools import wraps


def timer_decorator(func):
    """Decorator that measures function execution time"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        print(f"  [TIMER] {func.__name__} took {execution_time:.4f} seconds")
        return result
    return wrapper


@timer_decorator
def slow_function():
    """Simulates slow function"""
    time.sleep(0.5)
    return "Done!"


@timer_decorator
def fast_function():
    """Simulates fast function"""
    return "Quick!"


print("=" * 70)
print("EXAMPLE 4: TIMING DECORATOR (Measure Execution Time)")
print("=" * 70)

print("\nCalling slow_function():")
slow_function()

print("\nCalling fast_function():")
fast_function()
