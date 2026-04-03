# ==========================================
# DECORATORS IN PYTHON - COMPREHENSIVE GUIDE
# ==========================================

"""
DECORATORS - OVERVIEW
======================
Definition: A decorator is a function that modifies or enhances another 
function or class without permanently changing its source code.

Syntax: 
  @decorator_name
  def my_function():
      pass

Equivalent to:
  def my_function():
      pass
  my_function = decorator_name(my_function)

Key Concepts:
  - Decorators are functions that take a function as input
  - They return a modified version of that function
  - They use the @symbol for syntactic sugar
  - Can be chained together
  - Preserve original function using functools.wraps

Benefits:
  ✓ Code reuse: Apply same logic to multiple functions
  ✓ Separation of concerns: Keep business logic separate
  ✓ DRY principle: Don't Repeat Yourself
  ✓ Better readability and maintainability
"""

import time
from functools import wraps

print("=" * 70)
print("EXAMPLE 1: BASIC DECORATOR (Simple Function Enhancement)")
print("=" * 70)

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


print("Calling decorated function:")
say_hello()

print("\n" + "=" * 70)
print("EXAMPLE 2: DECORATOR WITH ARGUMENTS TO DECORATED FUNCTION")
print("=" * 70)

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


print("Calling add(5, 3):")
result = add(5, 3)
print()

@logger_decorator
def greet(name, greeting="Hello"):
    """Greet someone"""
    return f"{greeting}, {name}!"


print("Calling greet('Alice', greeting='Hi'):")
result = greet('Alice', greeting='Hi')

print("\n" + "=" * 70)
print("EXAMPLE 3: USING functools.wraps (PRESERVE METADATA)")
print("=" * 70)

"""
functools.wraps:
  - Preserves the original function's metadata
  - Keeps __name__, __doc__, and other attributes
  - BEST PRACTICE for creating decorators
"""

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


print(f"Function name: {multiply.__name__}")
print(f"Function docstring: {multiply.__doc__}")
print(f"Result: {multiply(4, 5)}")

print("\n" + "=" * 70)
print("EXAMPLE 4: TIMING DECORATOR (Measure Execution Time)")
print("=" * 70)

"""
Practical Decorator Example - Timing:
  - Measures how long a function takes to execute
  - Shows performance metrics
  - Useful for optimization
"""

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


print("Calling slow_function():")
slow_function()

print("\n" + "=" * 70)
print("EXAMPLE 5: VALIDATION DECORATOR (Input Validation)")
print("=" * 70)

"""
Validation Decorator:
  - Validates function arguments before execution
  - Raises exceptions for invalid inputs
  - Prevents invalid operations
"""

def validate_age(func):
    """Decorator that validates age argument"""
    @wraps(func)
    def wrapper(age):
        if not isinstance(age, int):
            print(f"  [VALIDATION] Error: age must be an integer, got {type(age)}")
            return None
        if age < 0 or age > 150:
            print(f"  [VALIDATION] Error: age must be between 0 and 150, got {age}")
            return None
        return func(age)
    return wrapper


@validate_age
def check_age_group(age):
    """Check age group based on age"""
    if age < 13:
        return "Child"
    elif age < 18:
        return "Teenager"
    else:
        return "Adult"


print("Calling check_age_group(25):")
print(f"  Result: {check_age_group(25)}")

print("\nCalling check_age_group(200):")
print(f"  Result: {check_age_group(200)}")

print("\nCalling check_age_group('twenty'):")
print(f"  Result: {check_age_group('twenty')}")

print("\n" + "=" * 70)
print("EXAMPLE 6: CACHING/MEMOIZATION DECORATOR")
print("=" * 70)

"""
Caching Decorator:
  - Stores function results to avoid recalculation
  - Improves performance for expensive operations
  - Trade-off: Memory vs Speed
"""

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


print("Calling fibonacci(5):")
print(f"  Result: {fibonacci(5)}")

print("\nCalling fibonacci(5) again (should use cache):")
print(f"  Result: {fibonacci(5)}")

print("\n" + "=" * 70)
print("EXAMPLE 7: DECORATOR WITH PARAMETERS")
print("=" * 70)

"""
Decorator with Parameters:
  - Decorator factory that takes arguments
  - Adds extra customization to decorators
  - Three levels: outer function, decorator, wrapper
"""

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


print("Calling greet_with_repeat('Bob') with @repeat(3):")
results = greet_with_repeat('Bob')
print(f"  Results: {results}")

print("\n" + "=" * 70)
print("EXAMPLE 8: STACKING DECORATORS (Multiple Decorators)")
print("=" * 70)

"""
Stacking Decorators:
  - Apply multiple decorators to one function
  - Executed from bottom to top
  - Each decorator wraps the previous one
"""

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


@decorator_a
@decorator_b
def decorated_function():
    """Function with stacked decorators"""
    print("  [FUNCTION] Executing")


print("Calling function with stacked decorators (@decorator_a @decorator_b):")
decorated_function()

print("\nExecution order: A → B → FUNCTION → B → A")

print("\n" + "=" * 70)
print("EXAMPLE 9: CLASS DECORATOR")
print("=" * 70)

"""
Class Decorator:
  - Decorators can also modify classes
  - Add methods or properties to classes
  - Enhance class behavior
"""

def add_methods(cls):
    """Decorator that adds methods to a class"""
    def say_hello(self):
        return f"Hello from {cls.__name__}"
    
    cls.say_hello = say_hello
    return cls


@add_methods
class Person:
    """Person class enhanced with decorator"""
    def __init__(self, name):
        self.name = name


person = Person("Alice")
print(f"Person: {person.name}")
print(f"Decorated method: {person.say_hello()}")

print("\n" + "=" * 70)
print("EXAMPLE 10: DECORATOR FOR EXCEPTION HANDLING")
print("=" * 70)

"""
Exception Handling Decorator:
  - Catch and handle exceptions gracefully
  - Log errors automatically
  - Provides fallback behavior
"""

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


print("Calling divide(10, 2):")
print(f"  Result: {divide(10, 2)}")

print("\nCalling divide(10, 0):")
print(f"  Result: {divide(10, 0)}")

print("\n" + "=" * 70)
print("EXAMPLE 11: AUTHENTICATION DECORATOR")
print("=" * 70)

"""
Authentication Decorator:
  - Check if user is authenticated before allowing function execution
  - Common in web applications
  - Role-based access control
"""

def require_auth(required_role='user'):
    """Decorator that checks authentication"""
    def decorator(func):
        @wraps(func)
        def wrapper(user_role=None, *args, **kwargs):
            if user_role is None:
                print(f"  [AUTH] Not authenticated!")
                return None
            if user_role != required_role:
                print(f"  [AUTH] Insufficient permissions! Required: {required_role}, Got: {user_role}")
                return None
            print(f"  [AUTH] User authenticated with role: {user_role}")
            return func(*args, **kwargs)
        return wrapper
    return decorator


@require_auth(required_role='admin')
def delete_user(user_id):
    """Delete a user (requires admin role)"""
    return f"User {user_id} deleted"


print("Calling delete_user with admin role:")
print(f"  Result: {delete_user(user_role='admin', user_id=123)}")

print("\nCalling delete_user with user role:")
print(f"  Result: {delete_user(user_role='user', user_id=123)}")

print("\nCalling delete_user without authentication:")
print(f"  Result: {delete_user(user_id=123)}")

print("\n" + "=" * 70)
print("DECORATORS - SUMMARY & BEST PRACTICES")
print("=" * 70)

"""
BEST PRACTICES:
  1. Always use @wraps from functools to preserve metadata
  2. Use *args and **kwargs for flexibility
  3. Keep decorators focused on a single responsibility
  4. Document what your decorator does
  5. Consider performance implications
  6. Use meaningful names for decorators
  7. Test decorators thoroughly
  8. Avoid side effects when possible

COMMON USE CASES:
  - Timing and performance monitoring
  - Logging and debugging
  - Input validation
  - Authentication and authorization
  - Caching and memoization
  - Error handling
  - Rate limiting
  - Database transaction management
  - API request/response handling
"""

print("\nAll decorator patterns covered!")
print("Decorators are powerful tools for code enhancement and reuse.")
print("=" * 70)
