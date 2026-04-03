# ==========================================
# EXAMPLE 4: GETTER AND SETTER METHODS
# ==========================================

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


print("=" * 50)
print("EXAMPLE 4: Getter and Setter Methods")
print("=" * 50)

person1 = Person("Alice", 25)
print(f"Name: {person1.get_name()}, Age: {person1.get_age()}")

# Valid update
person1.set_age(30)
print(f"After update - Age: {person1.get_age()}")

# Invalid update (validation fails)
person1.set_age(200)
print(f"Age remains: {person1.get_age()}")
