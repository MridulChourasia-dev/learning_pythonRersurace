# ==========================================
# EXAMPLE 10: EXCEPTION HANDLING DECORATOR
# ==========================================

"""
Exception Handling Decorator:
  - Catch and handle exceptions gracefully
  - Log errors automatically
  - Provides fallback behavior
"""

from functools import wraps


def handle_exceptions(func):
    """Decorator that handles exceptions"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ZeroDivisionError:
            print(f"  [ERROR] Cannot divide by zero!")
            return None
        except TypeError:
            print(f"  [ERROR] Invalid type passed!")
            return None
        except Exception as e:
            print(f"  [ERROR] Unexpected error: {e}")
            return None
    return wrapper


@handle_exceptions
def divide(a, b):
    """Divide two numbers"""
    return a / b


@handle_exceptions
def process_list(items):
    """Process list items"""
    return items[0] + items[1]


print("=" * 70)
print("EXAMPLE 10: EXCEPTION HANDLING DECORATOR")
print("=" * 70)

print("\nCalling divide(10, 2):")
print(f"  Result: {divide(10, 2)}")

print("\nCalling divide(10, 0) - causes ZeroDivisionError:")
print(f"  Result: {divide(10, 0)}")

print("\nCalling process_list([1, 2]):")
print(f"  Result: {process_list([1, 2])}")

print("\nCalling process_list('ab') - causes TypeError:")
print(f"  Result: {process_list('ab')}")
