# ==========================================
# EXAMPLE 8: ABSTRACTION WITH ABSTRACT BASE CLASS
# ==========================================

"""
ABSTRACTION
============
Definition: Hiding complex implementation details and showing only 
the essential bits of an object.

ABC (Abstract Base Class):
  - Prevents instantiation of parent class
  - Forces child classes to implement specific methods
  - Defines a contract for subclasses

Benefits:
  ✓ Enforces method implementation in subclasses
  ✓ Provides interface specification
  ✓ Prevents incomplete object creation
"""

from abc import ABC, abstractmethod


class Animal(ABC):
    """Abstract base class for all animals"""
    
    def __init__(self, name):
        self.name = name
    
    @abstractmethod
    def make_sound(self):
        """Every animal must make a sound"""
        pass
    
    @abstractmethod
    def move(self):
        """Every animal must move"""
        pass
    
    def sleep(self):
        """Concrete method - all animals sleep"""
        return f"{self.name} is sleeping"


class Dog(Animal):
    """Concrete implementation of Animal"""
    
    def make_sound(self):
        return f"{self.name} says: Woof Woof!"
    
    def move(self):
        return f"{self.name} runs on 4 legs"


class Bird(Animal):
    """Concrete implementation of Animal"""
    
    def make_sound(self):
        return f"{self.name} says: Chirp Chirp!"
    
    def move(self):
        return f"{self.name} flies in the sky"


# Cannot instantiate abstract class
# animal = Animal("Generic")  # This would raise an error

# But can instantiate concrete implementations
print("=" * 50)
print("EXAMPLE 8: Abstraction with Abstract Base Class")
print("=" * 50)

dog = Dog("Buddy")
bird = Bird("Tweety")

print(f"Dog: {dog.make_sound()}")
print(f"Dog: {dog.move()}")
print(f"Dog: {dog.sleep()}")

print(f"\nBird: {bird.make_sound()}")
print(f"Bird: {bird.move()}")
print(f"Bird: {bird.sleep()}")
