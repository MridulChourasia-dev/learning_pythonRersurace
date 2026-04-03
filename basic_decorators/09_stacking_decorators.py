# ==========================================
# EXAMPLE 8: STACKING DECORATORS
# ==========================================

"""
Stacking Decorators:
  - Apply multiple decorators to one function
  - Executed from bottom to top
  - Each decorator wraps the previous one
"""

from functools import wraps


def decorator_a(func):
    """First decorator"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("  [A] Before")
        result = func(*args, **kwargs)
        print("  [A] After")
        return result
    return wrapper


def decorator_b(func):
    """Second decorator"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("  [B] Before")
        result = func(*args, **kwargs)
        print("  [B] After")
        return result
    return wrapper


def decorator_c(func):
    """Third decorator"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("  [C] Before")
        result = func(*args, **kwargs)
        print("  [C] After")
        return result
    return wrapper


@decorator_a
@decorator_b
def two_decorator_function():
    """Function with two stacked decorators"""
    print("  [FUNCTION] Executing")


@decorator_a
@decorator_b
@decorator_c
def three_decorator_function():
    """Function with three stacked decorators"""
    print("  [FUNCTION] Executing")


print("=" * 70)
print("EXAMPLE 8: STACKING DECORATORS (Multiple Decorators)")
print("=" * 70)

print("\nCalling function with @decorator_a @decorator_b:")
two_decorator_function()

print("\n" + "-" * 70)
print("\nCalling function with @decorator_a @decorator_b @decorator_c:")
three_decorator_function()

print("\n" + "-" * 70)
print("\nExecution order for stacking: Applied from bottom to top")
print("  - Outermost: decorator_a")
print("  - Middle: decorator_b")
print("  - Innermost: decorator_c")
