# ==========================================
# EXAMPLE 1: BASIC DECORATOR
# ==========================================

"""
Basic Decorator:
  - Takes a function as input
  - Wraps it with additional functionality
  - Returns the modified function
"""

def my_decorator(func):
    """Basic decorator that prints before and after function execution"""
    def wrapper():
        print("  [DECORATOR] Before function execution")
        func()
        print("  [DECORATOR] After function execution")
    return wrapper


@my_decorator
def say_hello():
    """Original function"""
    print("  Hello World!")


print("=" * 70)
print("EXAMPLE 1: BASIC DECORATOR (Simple Function Enhancement)")
print("=" * 70)
print("\nCalling decorated function:")
say_hello()
