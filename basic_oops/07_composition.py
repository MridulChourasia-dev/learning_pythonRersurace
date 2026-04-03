# ==========================================
# EXAMPLE 7: COMPOSITION (HAS-A RELATIONSHIP)
# ==========================================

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
print("=" * 50)
print("EXAMPLE 7: Composition (Has-A Relationship)")
print("=" * 50)

engine = Engine("V8")
transmission = Transmission("Automatic")
advanced_car = AdvancedCar("Mercedes", engine, transmission)

print(f"Composition Example: {advanced_car.drive()}")
