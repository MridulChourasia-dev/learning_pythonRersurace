# ==========================================
# EXAMPLE 6: STATIC METHODS AND CLASS METHODS
# ==========================================

"""
STATIC METHODS AND CLASS METHODS
==================================

STATIC METHODS (@staticmethod):
  - Do NOT access instance (self) or class (cls) data
  - Called on the class itself, not an instance
  - Utility functions related to the class
  - Example: math.sqrt(), len()

CLASS METHODS (@classmethod):
  - Access class-level data (cls), not instance data
  - Can modify class variables
  - Often used for alternative constructors
  - First parameter is always 'cls' instead of 'self'

Usage:
"""


class MathOperations:
    pi = 3.14159
    
    @staticmethod
    def add(a, b):
        """Static method: doesn't need class or instance"""
        return a + b
    
    @staticmethod
    def multiply(a, b):
        """Static method: utility function"""
        return a * b
    
    @classmethod
    def circle_area(cls, radius):
        """Class method: uses class variable (pi)"""
        return cls.pi * radius * radius
    
    @classmethod
    def from_string(cls, string_data):
        """Alternative constructor"""
        a, b = map(float, string_data.split(','))
        return (a, b)


print("=" * 50)
print("EXAMPLE 6: Static Methods and Class Methods")
print("=" * 50)

# Static methods - called on class
print("Static Methods:")
print(f"Add: {MathOperations.add(5, 3)}")
print(f"Multiply: {MathOperations.multiply(5, 3)}")

# Class methods - called on class, uses class variables
print("\nClass Methods:")
print(f"Circle area (radius=5): {MathOperations.circle_area(5):.2f}")
