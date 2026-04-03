# ==========================================
# EXAMPLE 9: MULTIPLE INHERITANCE
# ==========================================

"""
MULTIPLE INHERITANCE
=====================
Definition: A class can inherit from multiple parent classes

C3 Linearization (Method Resolution Order - MRO):
  Python uses C3 Linearization to determine which parent method to call
  Use: Class.mro() or Class.__mro__ to see the order

Challenges:
  ⚠ Diamond problem: Same parent inherited through different paths
  ⚠ Complex inheritance hierarchies

When to use:
  ✓ When a class truly needs features from multiple sources
  ✓ With careful design to avoid conflicts
  ✓ Interfaces/Mixins pattern
"""


class Flyer:
    """Mixin class for flying capability"""
    
    def fly(self):
        return f"{self.__class__.__name__} is flying"


class Swimmer:
    """Mixin class for swimming capability"""
    
    def swim(self):
        return f"{self.__class__.__name__} is swimming"


class Duck(Flyer, Swimmer):
    """Duck inherits from both Flyer and Swimmer"""
    
    def quack(self):
        return "Duck says: Quack Quack!"


print("=" * 50)
print("EXAMPLE 9: Multiple Inheritance")
print("=" * 50)

duck = Duck()
print(f"Duck: {duck.quack()}")
print(f"Duck: {duck.fly()}")
print(f"Duck: {duck.swim()}")

# Method Resolution Order (MRO)
print(f"\nDuck MRO: {Duck.mro()}")
