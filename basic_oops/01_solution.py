# ==========================================
# OBJECT-ORIENTED PROGRAMMING (OOP) EXAMPLES
# ==========================================

"""
EXAMPLE 1: BASIC CLASS DEFINITION AND CONSTRUCTOR
==================================================
Concepts:
  - Class: A blueprint for creating objects
  - __init__: Constructor method that initializes object attributes
  - self: Reference to the instance of the class
  - Attributes: Variables that belong to an object

Notes:
  - __brand is a PRIVATE attribute (double underscore prefix)
    This means it cannot be accessed directly from outside the class
  - model is a PUBLIC attribute (single underscore or no underscore)
    This can be accessed directly from outside the class
  - Private attributes provide ENCAPSULATION for better security
"""


class Car:
    def __init__(self, brand, model):
        """
        Constructor method that runs when a Car object is created
        Args:
            brand (str): The car manufacturer brand
            model (str): The car model name
        """
        self.__brand = brand  # PRIVATE attribute (name mangling)
        self.model = model  # PUBLIC attribute

    def full_name(self):
        """
        Method to get the full name of the car
        Returns:
            str: Combined brand and model name
        """
        return f"{self.__brand} {self.model}"

    def get_brand(self):
        """
        Getter method to access the private __brand attribute
        This is called ENCAPSULATION - protecting attributes through methods

        Returns:
            str: The brand of the car

        Why use a getter method?
        - Provides controlled access to private attributes
        - Allows validation if needed in the future
        - Protects against accidental modifications
        """
        return self.__brand


print("=" * 50)
print("EXAMPLE 1: Basic Car Class")
print("=" * 50)

# Creating instances (objects) of the Car class
my_car = Car("Toyota", "Hilux")
print(f"Car 1 - Brand: {my_car.get_brand()}, Model: {my_car.model}")
print(f"Car 1 - Full Name: {my_car.full_name()}")

my_new_car = Car("Tata", "Safari")
print(f"Car 2 - Brand: {my_new_car.get_brand()}, Model: {my_new_car.model}")
print(f"Car 2 - Full Name: {my_new_car.full_name()}")

print("\n" + "=" * 50)
print("EXAMPLE 2: Inheritance and Extension")
print("=" * 50)

"""
EXAMPLE 2: INHERITANCE
=======================
Concepts:
  - Inheritance: Creating a new class based on an existing class
  - Parent Class (Base Class): Car - the class being inherited from
  - Child Class (Derived Class): ElectricCar - the class that inherits
  - super(): Function to access parent class methods
  - Method Overriding: Adding new functionality to inherited classes

Notes:
  - ElectricCar INHERITS all methods and attributes from Car
  - super().__init__() calls the parent class constructor
  - This avoids code duplication (DRY principle)
  - ElectricCar adds its own attribute: battery_size
  
Use Cases:
  - When you have classes that share common functionality
  - To create a hierarchy of related classes
  - To promote code reuse and maintenance 
"""


class ElectricCar(Car):
    """
    ElectricCar class that inherits from Car
    It has all the features of Car, plus additional features specific to electric cars
    """

    def __init__(self, brand, model, battery_size):
        """
        Constructor for ElectricCar
        Args:
            brand (str): The car brand
            model (str): The car model
            battery_size (str): The size of the battery (e.g., "85KWH")
        """
        # Call parent class constructor to initialize brand and model
        super().__init__(brand, model)
        # Add new attribute specific to electric cars
        self.battery_size = battery_size

    def charge_info(self):
        """Additional method specific to electric cars"""
        return f"{self.full_name()} has a {self.battery_size} battery"


# Creating an instance of ElectricCar
my_tesla = ElectricCar("Tesla", "Model S", "85KWH")

print(f"Car Brand: {my_tesla.get_brand()}")
print(f"Car Model: {my_tesla.model}")
print(f"Full Name: {my_tesla.full_name()}")
print(f"Battery Size: {my_tesla.battery_size}")
print(f"Info: {my_tesla.charge_info()}")

print("\n" + "=" * 50)
print("ENCAPSULATION SUMMARY")
print("=" * 50)

"""
ENCAPSULATION
==============
Definition: Bundling data (attributes) and methods together, 
and hiding internal details from the outside world.

Types of Attributes:
  1. Private (__attribute): Cannot be accessed directly outside the class
     Example: __brand - Use with getter methods
  
  2. Public (attribute): Can be accessed directly from outside
     Example: model - Direct access allowed
  
  3. Protected (_attribute): Convention-based, for internal use
     (Not truly enforced in Python, but considered private by convention)

Benefits:
  ✓ Data Protection: Prevents unintended access or modification
  ✓ Maintainability: Changes internal implementation without breaking code
  ✓ Validation: Can add checks in setter methods
  ✓ Security: Hide sensitive information

In this example:
  - __brand is PRIVATE (accessed via get_brand() method)
  - model is PUBLIC (accessed directly)
  - battery_size is PUBLIC (accessed directly)
"""

print("\nComparison:")
print(f"Public attribute (model): {my_tesla.model}")
print(f"Private attribute (brand via getter): {my_tesla.get_brand()}")
print(f"Public attribute (battery_size): {my_tesla.battery_size}")

print("\n" + "=" * 50)
print("EXAMPLE 3: Polymorphism")
print("=" * 50)

"""
POLYMORPHISM
==============
Definition: "Many forms" - Objects of different classes can be used 
in the same way, but behave differently.

Types:
  1. Method Overriding: Child class provides its own implementation 
     of parent class methods
  
  2. Duck Typing: If it walks like a duck and quacks like a duck, 
     it's a duck (Python style)

Benefits:
  ✓ Flexibility: Code can work with different object types
  ✓ Extensibility: Add new classes without changing existing code
  ✓ Maintainability: Cleaner and more organized code
"""


class Vehicle:
    """Parent class for all vehicles"""
    
    def start_engine(self):
        """Base method for starting engine"""
        raise NotImplementedError("Subclasses must implement start_engine()")
    
    def stop_engine(self):
        """Base method for stopping engine"""
        raise NotImplementedError("Subclasses must implement stop_engine()")


class Bike(Vehicle):
    """Bike class that implements Vehicle interface"""
    
    def start_engine(self):
        return "Bike engine started with a kick!"
    
    def stop_engine(self):
        return "Bike engine stopped"


class Truck(Vehicle):
    """Truck class that implements Vehicle interface"""
    
    def start_engine(self):
        return "Truck engine roared to life!"
    
    def stop_engine(self):
        return "Truck engine stopped with a power down"


# Polymorphism in action: Different objects, same interface
vehicles = [Bike(), Truck(), ElectricCar("Tesla", "Semi", "100KWH")]

print("Polymorphism Example:")
for vehicle in vehicles:
    if hasattr(vehicle, 'start_engine'):
        print(f"  {vehicle.__class__.__name__}: {vehicle.start_engine()}")

print("\n" + "=" * 50)
print("EXAMPLE 4: Getter and Setter Methods")
print("=" * 50)

"""
GETTER AND SETTER METHODS
===========================
Definition: Methods to control access and modification of private attributes

Getter: Method to retrieve a private attribute value
Setter: Method to safely set a private attribute value with validation

Benefits:
  ✓ Validation: Ensure valid data is set
  ✓ Controlled Access: Protect sensitive attributes
  ✓ Flexibility: Can add logic when getting/setting values
"""


class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    
    # Getter methods
    def get_name(self):
        return self.__name
    
    def get_age(self):
        return self.__age
    
    # Setter methods with validation
    def set_age(self, age):
        """Set age with validation"""
        if age < 0:
            print("Age cannot be negative!")
            return False
        if age > 150:
            print("Age seems unrealistic!")
            return False
        self.__age = age
        return True
    
    def set_name(self, name):
        """Set name with validation"""
        if len(name) < 2:
            print("Name must be at least 2 characters!")
            return False
        self.__name = name
        return True


person1 = Person("Alice", 25)
print(f"Name: {person1.get_name()}, Age: {person1.get_age()}")

# Valid update
person1.set_age(30)
print(f"After update - Age: {person1.get_age()}")

# Invalid update (validation fails)
person1.set_age(200)
print(f"Age remains: {person1.get_age()}")

print("\n" + "=" * 50)
print("EXAMPLE 5: Properties (Pythonic Getters/Setters)")
print("=" * 50)

"""
PROPERTIES
===========
Definition: A Pythonic way to use getters and setters using @property decorator

Advantages over traditional getter/setter:
  ✓ Cleaner syntax: Access like an attribute, not a method
  ✓ Readable: person.age instead of person.get_age()
  ✓ Encapsulation: Still protects private data
  ✓ Easy to refactor: No need to change external code
"""


class Student:
    def __init__(self, name, gpa):
        self._name = name
        self._gpa = gpa
    
    @property  # Getter
    def gpa(self):
        """Get GPA value"""
        return self._gpa
    
    @gpa.setter  # Setter
    def gpa(self, value):
        """Set GPA with validation"""
        if 0.0 <= value <= 4.0:
            self._gpa = value
        else:
            raise ValueError("GPA must be between 0.0 and 4.0")
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if len(value) > 0:
            self._name = value


student = Student("Bob", 3.8)
print(f"Student: {student.name}, GPA: {student.gpa}")

# Using property setter (looks like attribute assignment)
student.gpa = 3.9
print(f"Updated GPA: {student.gpa}")

# Validation works
try:
    student.gpa = 5.0  # Invalid
except ValueError as e:
    print(f"Error: {e}")

print("\n" + "=" * 50)
print("EXAMPLE 6: Static Methods and Class Methods")
print("=" * 50)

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


# Static methods - called on class
print("Static Methods:")
print(f"Add: {MathOperations.add(5, 3)}")
print(f"Multiply: {MathOperations.multiply(5, 3)}")

# Class methods - called on class, uses class variables
print("\nClass Methods:")
print(f"Circle area (radius=5): {MathOperations.circle_area(5):.2f}")

print("\n" + "=" * 50)
print("EXAMPLE 7: Composition (Has-A Relationship)")
print("=" * 50)

"""
COMPOSITION
===========
Definition: Building complex objects from simpler components 
("Has-A" relationship)

vs Inheritance ("Is-A" relationship):
  Inheritance: ElectricCar IS-A Car -> ElectricCar(Car)
  Composition: Car HAS-A Engine -> Car contains Engine object

When to use:
  ✓ More flexible than inheritance
  ✓ Avoids deep inheritance hierarchies
  ✓ Objects have independent lifespans
  ✓ Promotes code reuse through composition
"""


class Engine:
    def __init__(self, engine_type):
        self.engine_type = engine_type
    
    def start(self):
        return f"{self.engine_type} engine started"


class Transmission:
    def __init__(self, transmission_type):
        self.transmission_type = transmission_type
    
    def shift(self):
        return f"Shifted to {self.transmission_type}"


class AdvancedCar:
    def __init__(self, brand, engine, transmission):
        self.brand = brand
        self.engine = engine  # Composition: Car HAS-A Engine
        self.transmission = transmission  # Composition: Car HAS-A Transmission
    
    def drive(self):
        return f"{self.brand}: {self.engine.start()}, {self.transmission.shift()}"


# Creating composed objects
engine = Engine("V8")
transmission = Transmission("Automatic")
advanced_car = AdvancedCar("Mercedes", engine, transmission)

print(f"Composition Example: {advanced_car.drive()}")

print("\n" + "=" * 50)
print("EXAMPLE 8: Abstraction with Abstract Base Class")
print("=" * 50)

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
dog = Dog("Buddy")
bird = Bird("Tweety")

print(f"Dog: {dog.make_sound()}")
print(f"Dog: {dog.move()}")
print(f"Dog: {dog.sleep()}")

print(f"\nBird: {bird.make_sound()}")
print(f"Bird: {bird.move()}")
print(f"Bird: {bird.sleep()}")

print("\n" + "=" * 50)
print("EXAMPLE 9: Multiple Inheritance")
print("=" * 50)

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


duck = Duck()
print(f"Duck: {duck.quack()}")
print(f"Duck: {duck.fly()}")
print(f"Duck: {duck.swim()}")

# Method Resolution Order (MRO)
print(f"\nDuck MRO: {Duck.mro()}")

print("\n" + "=" * 50)
print("EXAMPLE 10: Dunder Methods (Magic Methods)")
print("=" * 50)

"""
DUNDER METHODS (Magic Methods)
================================
Definition: Special methods that allow objects to behave like built-in types
Format: Surrounded by double underscores __method__

Common Dunder Methods:
  __init__(): Constructor
  __str__(): String representation (user-friendly)
  __repr__(): Official string representation (developer-friendly)
  __eq__(): Equality comparison (==)
  __lt__(): Less than comparison (<)
  __add__(): Addition operator (+)
  __len__(): Length function
  __call__(): Make object callable like a function
  __getitem__(): Indexing support
  __setitem__(): Assignment via indexing
  __del__(): Destructor

Benefits:
  ✓ Natural syntax: Use operators instead of methods
  ✓ Intuitive: Object behaves like built-in types
  ✓ Pythonic: Follows Python conventions
"""


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        """User-friendly string representation"""
        return f"'{self.title}' by {self.author}"
    
    def __repr__(self):
        """Developer-friendly string representation"""
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    def __eq__(self, other):
        """Compare two books by title and author"""
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.author == other.author
    
    def __lt__(self, other):
        """Compare books by number of pages"""
        return self.pages < other.pages
    
    def __len__(self):
        """Return number of pages"""
        return self.pages
    
    def __add__(self, other):
        """Add two books (return total pages)"""
        if isinstance(other, Book):
            return self.pages + other.pages
        return NotImplemented
    
    def __call__(self, message=""):
        """Make book object callable"""
        return f"Reading {self.title}{' - ' + message if message else ''}"


book1 = Book("Python Basics", "John Doe", 300)
book2 = Book("Python Advanced", "Jane Smith", 400)

print(f"str(): {str(book1)}")
print(f"repr(): {repr(book1)}")
print(f"Equality: {book1 == book2}")
print(f"Less than: {book1 < book2}")
print(f"Length: {len(book1)} pages")
print(f"Addition: {book1 + book2} total pages")
print(f"Callable: {book1('Chapter 1')}")

print("\n" + "=" * 50)
print("EXAMPLE 11: OOP Principles Summary")
print("=" * 50)

"""
THE FOUR PILLARS OF OOP
========================

1. ENCAPSULATION
   - Bundle data and methods together
   - Hide internal details (private attributes)
   - Use getters/setters for controlled access
   - Example: Private __brand attribute in Car class

2. INHERITANCE
   - Create new classes based on existing ones
   - Reuse code and establish relationships
   - Use super() to call parent methods
   - Example: ElectricCar inherits from Car

3. POLYMORPHISM
   - Objects of different classes behave the same way
   - Method overriding in subclasses
   - Duck typing: If it acts like X, treat it as X
   - Example: Different Vehicle types with start_engine()

4. ABSTRACTION
   - Show only essential features, hide complexity
   - Use abstract base classes (ABC)
   - Define interfaces that subclasses must implement
   - Example: Animal abstract class with abstract methods

BONUS PRINCIPLES:
- DRY (Don't Repeat Yourself): Reuse code
- SOLID: Design principles for maintainable software
- Composition over Inheritance: Combine objects instead of inheriting
"""

print("\nAll OOP concepts covered! Review the examples above for understanding.")
print("=" * 50)
