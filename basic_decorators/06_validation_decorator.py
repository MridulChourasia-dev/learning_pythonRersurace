# ==========================================
# EXAMPLE 5: VALIDATION DECORATOR
# ==========================================

"""
Validation Decorator:
  - Validates function arguments before execution
  - Raises exceptions for invalid inputs
  - Prevents invalid operations
"""

from functools import wraps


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


print("=" * 70)
print("EXAMPLE 5: VALIDATION DECORATOR (Input Validation)")
print("=" * 70)

print("\nCalling check_age_group(25):")
print(f"  Result: {check_age_group(25)}")

print("\nCalling check_age_group(200):")
print(f"  Result: {check_age_group(200)}")

print("\nCalling check_age_group('twenty'):")
print(f"  Result: {check_age_group('twenty')}")
