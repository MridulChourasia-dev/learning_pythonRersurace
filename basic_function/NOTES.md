# BASIC FUNCTIONS - Complete Guide

## Folder Overview
This folder contains **10 examples** demonstrating Python function concepts, from basic definitions to more advanced usage patterns.

---

## Key Concepts

### 1. **What is a Function?**
A function is a reusable block of code that performs a specific task. It helps us avoid code repetition and makes programs more organized and maintainable.

```python
def function_name(parameters):
    """Docstring explaining what the function does"""
    # Code body
    return result  # Optional return statement
```

---

## Function Components

| Component | Purpose | Example |
|-----------|---------|---------|
| `def` keyword | Declares a function | `def greet():` |
| Function name | Identifies the function | `greet`, `calculate_sum` |
| Parameters | Input values (optional) | `def add(a, b):` |
| Docstring | Documentation for the function | `"""This adds two numbers"""` |
| Body | Code that executes | `return a + b` |
| Return statement | Sends output back to caller | `return result` |

---

## File-by-File Breakdown

### `01_solution.py` - Square of a Number
**Concept:** Basic function with return statement
```python
def square_of_num(number):
    return number ** 2
```
**Key Points:**
- Simple function that takes one parameter
- Returns the squared value
- Can be called multiple times with different values

---

### `02_solution.py` - Sum of Two Numbers
**Concept:** Functions with multiple parameters
```python
def add(a, b):
    return a + b
```
**Key Points:**
- Accepts two parameters
- Returns their sum
- Foundation for understanding parameter passing

---

### `03_solution.py` - Finding Maximum Value
**Concept:** Decision making inside functions
```python
def max_of_two(a, b):
    if a > b:
        return a
    else:
        return b
```
**Key Points:**
- Combines conditional logic with functions
- Demonstrates control flow inside functions

---

### `04_solution.py` - Greatest of Three Numbers
**Concept:** Nested conditions and comparisons
```python
def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
```
**Key Points:**
- Handles multiple comparisons
- Uses compound conditions (and operator)
- Introduces logical operators

---

### `05_function.py` - Factorial Calculation
**Concept:** Recursive functions (function calling itself)
```python
def factorial(n):
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)
```
**Key Points:**
- Base case: when to stop recursion
- Recursive case: function calling itself
- Important for understanding algorithms

---

### `06_solution.py` - Even/Odd Checker
**Concept:** Boolean functions returning True/False
```python
def is_even(number):
    return number % 2 == 0
```
**Key Points:**
- Returns boolean values
- Uses modulo operator (%)
- Useful for filtering and conditions

---

### `07_solution.py` - String Operations
**Concept:** Functions working with strings
```python
def reverse_string(text):
    return text[::-1]
```
**Key Points:**
- String slicing with negative indices
- Demonstrates string manipulation
- Immutability of strings in Python

---

### `08_solution.py` - List Operations
**Concept:** Functions working with collections
```python
def sum_of_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
```
**Key Points:**
- Iterating through lists
- Accumulating values
- Working with built-in functions like `sum()`

---

### `09_solution.py` - Average Calculator
**Concept:** Functions with multiple operations
```python
def calculate_average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)
```
**Key Points:**
- Input validation (checking if list is empty)
- Multiple operations in one function
- Error prevention with conditions

---

### `10_solution.py` - Temperature Converter
**Concept:** Practical real-world functions
```python
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
```
**Key Points:**
- Real-world application
- Mathematical calculations
- Formula-based functions

---

## Function Types

### 1. **Functions with No Parameters**
```python
def greet():
    print("Hello, World!")
```

### 2. **Functions with Parameters**
```python
def greet(name):
    print(f"Hello, {name}!")
```

### 3. **Functions with Return Values**
```python
def add(a, b):
    return a + b
```

### 4. **Functions with Multiple Return Values**
```python
def get_min_max(numbers):
    return min(numbers), max(numbers)

minimum, maximum = get_min_max([1, 5, 3])
```

### 5. **Functions with Default Parameters**
```python
def greet(name="User"):
    print(f"Hello, {name}!")
```

### 6. **Functions with Variable Arguments**
```python
def add_all(*numbers):
    return sum(numbers)

print(add_all(1, 2, 3, 4, 5))  # Output: 15
```

---

## Best Practices

✅ **DO:**
- Give functions descriptive names
- Keep functions small and focused
- Add docstrings to explain purpose
- Use meaningful parameter names
- Handle edge cases and errors
- Return consistent types

❌ **DON'T:**
- Use overly complex logic in one function
- Modify global variables without reason
- Have side effects that aren't documented
- Ignore error cases
- Create functions that do too many things

---

## Common Patterns

### Pattern 1: Validation
```python
def is_valid_age(age):
    return 0 <= age <= 150
```

### Pattern 2: Filtering
```python
def filter_numbers(numbers, threshold):
    return [n for n in numbers if n > threshold]
```

### Pattern 3: Transformation
```python
def double_values(numbers):
    return [n * 2 for n in numbers]
```

### Pattern 4: Aggregation
```python
def calculate_statistics(numbers):
    return {
        'sum': sum(numbers),
        'average': sum(numbers) / len(numbers),
        'max': max(numbers),
        'min': min(numbers)
    }
```

---

## Learning Path

1. **Start:** 01_solution.py - 02_solution.py (Basic functions)
2. **Progress:** 03_solution.py - 04_solution.py (Conditionals in functions)
3. **Advanced:** 05_function.py (Recursion concept)
4. **Practical:** 06_solution.py - 10_solution.py (Real-world applications)

---

## Summary

Functions are the building blocks of Python programming. They enable:
- **Code Reusability:** Write once, use many times
- **Readability:** Clear, organized code
- **Maintainability:** Easy to update and debug
- **Modularity:** Break problems into smaller pieces
- **Testability:** Easy to test individual functions

Master functions to become proficient in Python!
