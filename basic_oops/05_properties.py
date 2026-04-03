# ==========================================
# EXAMPLE 5: PROPERTIES (PYTHONIC GETTERS/SETTERS)
# ==========================================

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


print("=" * 50)
print("EXAMPLE 5: Properties (Pythonic Getters/Setters)")
print("=" * 50)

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
