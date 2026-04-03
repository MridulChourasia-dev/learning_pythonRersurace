# ==========================================
# EXAMPLE 7: DECORATOR WITH PARAMETERS
# ==========================================

"""
Decorator with Parameters:
  - Decorator factory that takes arguments
  - Adds extra customization to decorators
  - Three levels: outer function, decorator, wrapper
"""

from functools import wraps


def repeat(times):
    """Decorator factory that repeats function execution"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            results = []
            for i in range(times):
                print(f"  [REPEAT] Execution #{i + 1}")
                result = func(*args, **kwargs)
                results.append(result)
            return results
        return wrapper
    return decorator


@repeat(3)
def greet_with_repeat(name):
    """Greet someone"""
    return f"Hello, {name}!"


@repeat(2)
def say_goodbye(name):
    """Say goodbye"""
    return f"Goodbye, {name}!"


print("=" * 70)
print("EXAMPLE 7: DECORATOR WITH PARAMETERS")
print("=" * 70)

print("\nCalling greet_with_repeat('Bob') with @repeat(3):")
results = greet_with_repeat('Bob')
print(f"  Results: {results}")

print("\n" + "-" * 70)
print("\nCalling say_goodbye('Alice') with @repeat(2):")
results = say_goodbye('Alice')
print(f"  Results: {results}")
