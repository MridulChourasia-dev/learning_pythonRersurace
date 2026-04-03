# ==========================================
# EXAMPLE 11: AUTHENTICATION DECORATOR
# ==========================================

"""
Authentication Decorator:
  - Check if user is authenticated before allowing function execution
  - Common in web applications
  - Role-based access control
"""

from functools import wraps


def require_auth(required_role='user'):
    """Decorator that checks authentication"""
    def decorator(func):
        @wraps(func)
        def wrapper(user_role=None, *args, **kwargs):
            if user_role is None:
                print(f"  [AUTH] Not authenticated!")
                return None
            if user_role != required_role:
                print(f"  [AUTH] Insufficient permissions!")
                print(f"         Required: {required_role}, Got: {user_role}")
                return None
            print(f"  [AUTH] User authenticated with role: {user_role}")
            return func(*args, **kwargs)
        return wrapper
    return decorator


@require_auth(required_role='admin')
def delete_user(user_id):
    """Delete a user (requires admin role)"""
    return f"User {user_id} deleted"


@require_auth(required_role='user')
def view_profile(user_id):
    """View user profile (requires user role)"""
    return f"Viewing profile of user {user_id}"


print("=" * 70)
print("EXAMPLE 11: AUTHENTICATION DECORATOR")
print("=" * 70)

print("\n--- delete_user function (requires 'admin' role) ---")

print("\nCalling delete_user with admin role:")
print(f"  Result: {delete_user(user_role='admin', user_id=123)}")

print("\nCalling delete_user with user role:")
print(f"  Result: {delete_user(user_role='user', user_id=123)}")

print("\nCalling delete_user without authentication:")
print(f"  Result: {delete_user(user_id=123)}")

print("\n" + "-" * 70)
print("\n--- view_profile function (requires 'user' role) ---")

print("\nCalling view_profile with user role:")
print(f"  Result: {view_profile(user_role='user', user_id=456)}")

print("\nCalling view_profile with admin role:")
print(f"  Result: {view_profile(user_role='admin', user_id=456)}")
