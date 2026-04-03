# ==========================================
# EXAMPLE 6: CACHING/MEMOIZATION DECORATOR
# ==========================================

"""
Caching Decorator:
  - Stores function results to avoid recalculation
  - Improves performance for expensive operations
  - Trade-off: Memory vs Speed
"""

from functools import wraps


def memoize(func):
    """Decorator that caches function results"""
    cache = {}
    
    @wraps(func)
    def wrapper(n):
        if n not in cache:
            print(f"  [CACHE] Computing result for {n}")
            cache[n] = func(n)
        else:
            print(f"  [CACHE] Returning cached result for {n}")
        return cache[n]
    
    return wrapper


@memoize
def fibonacci(n):
    """Calculate fibonacci number (expensive operation)"""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print("=" * 70)
print("EXAMPLE 6: CACHING/MEMOIZATION DECORATOR")
print("=" * 70)

print("\nCalling fibonacci(5):")
print(f"  Result: {fibonacci(5)}")

print("\nCalling fibonacci(5) again (should use cache):")
print(f"  Result: {fibonacci(5)}")

print("\nCalling fibonacci(6):")
print(f"  Result: {fibonacci(6)}")
