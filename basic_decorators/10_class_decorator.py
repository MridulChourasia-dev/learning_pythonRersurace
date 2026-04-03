# ==========================================
# EXAMPLE 9: CLASS DECORATOR
# ==========================================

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
    
    def say_goodbye(self):
        return f"Goodbye from {cls.__name__}"
    
    cls.say_hello = say_hello
    cls.say_goodbye = say_goodbye
    return cls


@add_methods
class Person:
    """Person class enhanced with decorator"""
    def __init__(self, name):
        self.name = name


@add_methods
class Animal:
    """Animal class enhanced with decorator"""
    def __init__(self, species):
        self.species = species


print("=" * 70)
print("EXAMPLE 9: CLASS DECORATOR")
print("=" * 70)

person = Person("Alice")
print(f"\nPerson: {person.name}")
print(f"  say_hello(): {person.say_hello()}")
print(f"  say_goodbye(): {person.say_goodbye()}")

print("\n" + "-" * 70)

animal = Animal("Dog")
print(f"\nAnimal: {animal.species}")
print(f"  say_hello(): {animal.say_hello()}")
print(f"  say_goodbye(): {animal.say_goodbye()}")
