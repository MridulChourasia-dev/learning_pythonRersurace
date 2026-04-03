# ==========================================
# EXAMPLE 3: POLYMORPHISM
# ==========================================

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


class Car:
    """Car class for ElectricCar example"""
    
    def __init__(self, brand, model):
        self._brand = brand
        self.model = model
    
    def full_name(self):
        return f"{self._brand} {self.model}"


class ElectricCar(Car):
    """ElectricCar class that inherits from Car"""
    
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size


# Polymorphism in action: Different objects, same interface
vehicles = [
    Bike(),
    Truck(),
    ElectricCar("Tesla", "Semi", "100KWH")
]

print("=" * 50)
print("EXAMPLE 3: Polymorphism")
print("=" * 50)

print("Polymorphism Example:")
for vehicle in vehicles:
    if hasattr(vehicle, 'start_engine'):
        print(f"  {vehicle.__class__.__name__}: {vehicle.start_engine()}")
