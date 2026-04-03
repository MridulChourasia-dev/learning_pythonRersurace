# ==========================================
# EXAMPLE 2: DECORATOR WITH ARGUMENTS
# ==========================================

"""
Decorator with function arguments:
  - Use *args and **kwargs to pass arguments to decorated function
  - Allows decorator to work with any function signature
"""

def logger_decorator(func):
    """Decorator that logs function calls with arguments"""
    def wrapper(*args, **kwargs):
        print(f"  [LOG] Calling function: {func.__name__}")
        print(f"  [LOG] Arguments: args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"  [LOG] Function returned: {result}")
        return result
    return wrapper


@logger_decorator
def add(a, b):
    """Add two numbers"""
    return a + b


@logger_decorator
def greet(name, greeting="Hello"):
    """Greet someone"""
    return f"{greeting}, {name}!"


print("=" * 70)
print("EXAMPLE 2: DECORATOR WITH ARGUMENTS TO DECORATED FUNCTION")
print("=" * 70)

print("\nCalling add(5, 3):")
result = add(5, 3)

print("\n" + "-" * 70)
print("\nCalling greet('Alice', greeting='Hi'):")
result = greet('Alice', greeting='Hi')
