# ==========================================
# EXAMPLE 2: INHERITANCE AND EXTENSION
# ==========================================

"""
INHERITANCE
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
        Returns:
            str: The brand of the car
        """
        return self.__brand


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

print("=" * 50)
print("EXAMPLE 2: Inheritance")
print("=" * 50)

print(f"Car Brand: {my_tesla.get_brand()}")
print(f"Car Model: {my_tesla.model}")
print(f"Full Name: {my_tesla.full_name()}")
print(f"Battery Size: {my_tesla.battery_size}")
print(f"Info: {my_tesla.charge_info()}")
