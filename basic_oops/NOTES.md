# OBJECT-ORIENTED PROGRAMMING (OOP) - Complete Guide

## Folder Overview
This folder contains examples demonstrating **Object-Oriented Programming (OOP)** - a fundamental programming paradigm that organizes code around **objects** and **classes** rather than functions and data.

---

## What is OOP?

**Object-Oriented Programming** is a programming paradigm based on the concept of "objects," which contain data (attributes) and methods (functions). OOP helps create organized, reusable, and maintainable code.

---

## The 4 Pillars of OOP

### 1. **Encapsulation** - Hide Internal Details
**Definition:** Bundling data and methods together, and hiding internal details from the outside world.

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Private attribute
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
    
    def get_balance(self):
        return self.__balance  # Controlled access
```

**Benefits:**
- Protects internal state
- Prevents accidental modifications
- Allows validation before changes

---

### 2. **Inheritance** - Reuse Code and Extend Functionality
**Definition:** Creating new classes based on existing classes, inheriting their attributes and methods.

```python
class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    
    def info(self):
        return f"Brand: {self.brand}"

class Car(Vehicle):  # Car inherits from Vehicle
    def __init__(self, brand, doors):
        super().__init__(brand)
        self.doors = doors
```

**Benefits:**
- Code reuse
- Logical hierarchy
- Extensibility

---

### 3. **Polymorphism** - Same Interface, Different Behaviors
**Definition:** Objects of different classes can be used interchangeably, but respond differently to the same method.

```python
class Dog:
    def sound(self):
        return "Woof!"

class Cat:
    def sound(self):
        return "Meow!"

# Both can use sound() method but behave differently
for animal in [Dog(), Cat()]:
    print(animal.sound())
```

**Benefits:**
- Flexibility
- Easy to extend
- Cleaner code

---

### 4. **Abstraction** - Simplify Complexity
**Definition:** Hiding complex implementation details and showing only essential features.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14 * self.radius ** 2
```

**Benefits:**
- Reduced complexity
- Clear interfaces
- Easy to maintain

---

## Core OOP Concepts

### Classes and Objects

**Class:** Blueprint for creating objects
```python
class Car:
    # Class variable (shared by all instances)
    total_cars = 0
    
    def __init__(self, brand, model):
        # Instance variables (unique to each object)
        self.brand = brand
        self.model = model
        Car.total_cars += 1
```

**Object:** Instance of a class
```python
my_car = Car("Toyota", "Camry")  # Creating an object
```

---

### Constructor (`__init__`)
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"Person created: {name}")

person = Person("Alice", 30)  # __init__ is called automatically
```

**Purpose:**
- Initialize object attributes
- Perform setup operations
- Called automatically when object is created

---

### Methods

**Instance Methods:** Operate on instance data
```python
class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):  # Instance method
        return 3.14 * self.radius ** 2
```

**Class Methods:** Operate on class data
```python
class Counter:
    count = 0
    
    @classmethod
    def increment(cls):
        cls.count += 1
    
    @classmethod
    def get_count(cls):
        return cls.count
```

**Static Methods:** Don't use instance or class data
```python
class MathHelper:
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b
```

---

### Attributes

**Public Attributes:** Accessible from outside
```python
class Car:
    def __init__(self, brand):
        self.brand = brand  # Public
```

**Private Attributes:** Hidden from outside (name mangling)
```python
class Car:
    def __init__(self, brand):
        self.__brand = brand  # Private (double underscore)
    
    def get_brand(self):
        return self.__brand
```

**Protected Attributes:** Convention for internal use
```python
class Car:
    def __init__(self, brand):
        self._brand = brand  # Protected (single underscore)
```

---

## File-by-File Breakdown

### `01_solution.py` - Car Class with Inheritance

**Concepts Demonstrated:**
1. **Basic Class Definition**
   - `__init__` constructor
   - Instance attributes
   - Instance methods

2. **Encapsulation**
   - Private attribute: `__brand`
   - Public attribute: `model`
   - Getter method: `get_brand()`

3. **Inheritance**
   - `ElectricCar` inherits from `Car`
   - `super().__init__()` calls parent constructor
   - Adding new attributes specific to child class

4. **Method Overriding**
   - Child can redefine parent methods
   - `super()` to call parent methods

**Example Code Structure:**
```python
# Parent Class
class Car:
    def __init__(self, brand, model):
        self.__brand = brand  # Private
        self.model = model    # Public
    
    def get_brand(self):
        return self.__brand
    
    def full_name(self):
        return f"{self.__brand} {self.model}"

# Child Class
class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

# Usage
my_tesla = ElectricCar("Tesla", "Model S", "85KWH")
```

---

## Access Modifiers in Python

| Modifier | Syntax | Access Level | Use Case |
|----------|--------|--------------|----------|
| Public | `attribute` | Anywhere | User-facing features |
| Protected | `_attribute` | Convention | Internal use |
| Private | `__attribute` | Class only | Hide internal details |

---

## Inheritance Types

### 1. Single Inheritance
```python
class Animal:
    pass

class Dog(Animal):  # Dog inherits from Animal
    pass
```

### 2. Multiple Inheritance
```python
class Swimmer:
    def swim(self):
        print("Swimming")

class Flyer:
    def fly(self):
        print("Flying")

class Duck(Swimmer, Flyer):  # Duck inherits from both
    pass
```

### 3. Multi-level Inheritance
```python
class Animal:
    pass

class Dog(Animal):
    pass

class ServiceDog(Dog):  # Inherits from Dog, which inherits from Animal
    pass
```

---

## Common OOP Patterns

### Pattern 1: Factory Pattern
```python
class AnimalFactory:
    @staticmethod
    def create_animal(animal_type):
        if animal_type == "dog":
            return Dog()
        elif animal_type == "cat":
            return Cat()
```

### Pattern 2: Singleton Pattern
```python
class Database:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
```

### Pattern 3: Decorator Pattern
```python
class CoffeeDecorator:
    def __init__(self, coffee):
        self.coffee = coffee
    
    def cost(self):
        return self.coffee.cost() + 0.5
```

---

## Best Practices

✅ **DO:**
- Use meaningful class and method names
- Encapsulate internal data with private attributes
- Use inheritance for "is-a" relationships
- Use composition for "has-a" relationships
- Document docstrings for classes and methods
- Keep classes focused on single responsibility

❌ **DON'T:**
- Create overly deep inheritance hierarchies
- Use too many methods in one class
- Mixing public and private attributes confusingly
- Violate the Liskov Substitution Principle
- Create circular dependencies

---

## Common Mistakes

### Mistake 1: Forgetting `self`
```python
# Wrong
class Car:
    def speed(self):
        return 100  # Should be self.speed

# Correct
class Car:
    def __init__(self):
        self.speed = 100
```

### Mistake 2: Not Calling Parent Constructor
```python
# Wrong
class ElectricCar(Car):
    def __init__(self, brand, model, battery):
        self.battery = battery  # forgot super().__init__

# Correct
class ElectricCar(Car):
    def __init__(self, brand, model, battery):
        super().__init__(brand, model)
        self.battery = battery
```

### Mistake 3: Modifying Shared List Attributes
```python
# Wrong - shared across all instances!
class Group:
    members = []  # Class variable
    
    def add_member(self, name):
        self.members.append(name)

g1 = Group()
g1.add_member("Alice")
g2 = Group()
print(g2.members)  # ['Alice'] - SHARED!

# Correct
class Group:
    def __init__(self):
        self.members = []  # Instance variable
```

---

## OOP vs Procedural Programming

| Aspect | Procedural | OOP |
|--------|-----------|-----|
| **Focus** | Functions | Objects |
| **Data** | Global variables | Encapsulated attributes |
| **Reusability** | Functions | Inheritance and composition |
| **Scalability** | Harder with size | Easier with organization |
| **Real-world match** | Abstract | Natural |

---

## When to Use OOP

Use OOP when:
- Building large, complex systems
- Code needs to be reused and extended
- You need to model real-world entities
- Multiple developers are working on code
- You need clear organization and structure

Use Procedural when:
- Writing simple scripts
- Quick prototypes
- Heavy computation without data modeling
- Functional programming is more suitable

---

## Magic Methods (Dunder Methods)

```python
class Car:
    def __init__(self, brand):
        self.brand = brand
    
    def __str__(self):  # User-friendly string representation
        return f"Car: {self.brand}"
    
    def __repr__(self):  # Developer-friendly representation
        return f"Car('{self.brand}')"
    
    def __eq__(self, other):  # Equality comparison
        return self.brand == other.brand
    
    def __lt__(self, other):  # Less than comparison
        return self.brand < other.brand
```

---

## Summary

**Object-Oriented Programming** provides:

1. **Organization:** Group related data and methods
2. **Reusability:** Inherit from existing classes
3. **Maintainability:** Clear structure and encapsulation
4. **Scalability:** Easily extend with new classes
5. **Flexibility:** Polymorphism and abstraction

**The 4 Pillars:**
- **Encapsulation:** Hide internal details
- **Inheritance:** Reuse and extend code
- **Polymorphism:** Same interface, different behavior
- **Abstraction:** Simplify complexity

Master OOP to become a professional programmer and build robust, scalable applications!
