# ==========================================
# EXAMPLE 3: USING functools.wraps
# ==========================================

"""
functools.wraps:
  - Preserves the original function's metadata
  - Keeps __name__, __doc__, and other attributes
  - BEST PRACTICE for creating decorators
"""

from functools import wraps


def proper_decorator(func):
    """Decorator using functools.wraps"""
    @wraps(func)  # Preserves metadata
    def wrapper(*args, **kwargs):
        print(f"  [DECORATOR] Executing: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


@proper_decorator
def multiply(x, y):
    """Multiply two numbers"""
    return x * y


print("=" * 70)
print("EXAMPLE 3: USING functools.wraps (PRESERVE METADATA)")
print("=" * 70)

print(f"\nFunction name: {multiply.__name__}")
print(f"Function docstring: {multiply.__doc__}")
print(f"Result of multiply(4, 5): {multiply(4, 5)}")

print("\n" + "-" * 70)
print("\nWithout @wraps, the wrapper function would lose original metadata!")
print("This is why @wraps is a BEST PRACTICE.")
