# SCOPES AND CLOSURES - Complete Guide

## Folder Overview
This folder contains comprehensive examples demonstrating Python's **variable scope** and **closure** concepts - crucial for understanding variable lifetime and accessibility.

---

## Key Concepts Overview

### What is Scope?
**Scope** is the region of code where a variable can be accessed. Understanding scope prevents errors and helps write secure code.

### What are Closures?
A **closure** is a function that "remembers" variables from the enclosing scope where it was defined, even after the enclosing function returns.

---

## The 4 Levels of Scope: LEGB Rule

### 1. **Local (L)** - Inside the Current Function
```python
def my_function():
    x = 10  # Local to my_function
    return x
```
- Variables defined inside a function
- Only accessible within that function
- Created when function is called, destroyed when it returns

### 2. **Enclosing (E)** - Inside Enclosing Function (Nested Functions)
```python
def outer():
    y = 20  # Enclosing scope for inner()
    
    def inner():
        print(y)  # Can access y
    
    inner()
```
- Variables in outer functions that contain inner functions
- Accessible to nested functions
- Creates foundation for closures

### 3. **Global (G)** - At Module Level
```python
z = 30  # Global scope

def my_function():
    print(z)  # Can access global z
```
- Variables defined at the top level of a module
- Accessible throughout the entire module
- Exist for the program's lifetime

### 4. **Built-in (B)** - Python's Built-in Namespace
```python
print(len([1, 2, 3]))  # len() is built-in
print(abs(-5))         # abs() is built-in
```
- Python's pre-defined functions and constants
- Always available without importing
- Examples: `print()`, `len()`, `range()`, `abs()`

---

## File Breakdown: `01_scops.py`

### Example 1: Global Scope
```python
global_variable = "I am global"

def example_global_scope():
    print(f"Global variable: {global_variable}")
```
**Concept:** Functions can access global variables without special declaration

---

### Example 2: Local Scope
```python
def example_local_scope():
    local_variable = "I am local"
    print(f"Local variable: {local_variable}")
    # local_variable is destroyed here
```
**Concept:** Variables inside functions are local to that function only

---

### Example 3: Enclosing Scope
```python
def outer_function():
    enclosing_variable = "I am in enclosing scope"
    
    def inner_function():
        print(f"From inner function: {enclosing_variable}")
    
    inner_function()
```
**Concept:** Inner functions can access variables from outer (enclosing) functions

---

### Example 4: LEGB Rule in Action
```python
x = "global x"

def function1():
    x = "function1 x"  # Local to function1
    
    def function2():
        x = "function2 x"  # Local to function2
        print(f"Inside function2: {x}")  # Prints "function2 x"
    
    print(f"Inside function1: {x}")  # Prints "function1 x"
    function2()

print(f"Global x: {x}")  # Prints "global x"
function1()
```
**Key Point:** Python searches for variables in this order: Local → Enclosing → Global → Built-in

---

### Example 5: The `global` Keyword
```python
counter = 0

def increment_global():
    global counter  # Declare intention to modify global variable
    counter += 1
    print(f"Counter: {counter}")
```
**Concept:**
- Without `global`, assignment creates a new local variable
- With `global`, you modify the actual global variable
- Use cautiously - global variables can make debugging harder

---

### Example 6: The `nonlocal` Keyword
```python
def outer():
    count = 0
    
    def inner():
        nonlocal count  # Modify enclosing scope variable
        count += 1
        print(f"Count: {count}")
    
    inner()  # Count: 1
    inner()  # Count: 2
```
**Concept:**
- `nonlocal` lets you modify variables in enclosing scope
- Similar to `global` but for the enclosing function
- Essential for creating stateful closures

---

### Example 7: Closures - Basic Example
```python
def make_multiplier(factor):
    def multiplier(number):
        return number * factor  # Accesses 'factor' from enclosing scope
    return multiplier

multiply_by_2 = make_multiplier(2)
multiply_by_5 = make_multiplier(5)

print(multiply_by_2(10))  # Output: 20
print(multiply_by_5(10))  # Output: 50
```
**Key Points:**
- The inner function "closes over" the variable `factor`
- Each closure has its own independent `factor` value
- The variable persists even after `make_multiplier()` returns

**Why Closures Matter:**
- Data encapsulation: `factor` is private to the closure
- Function factories: Generate specialized functions
- Callbacks and event handlers
- Decorators

---

### Example 8: Closures with State (Counter)
```python
def create_counter():
    count = 0
    
    def increment():
        nonlocal count
        count += 1
        return count
    
    def decrement():
        nonlocal count
        count -= 1
        return count
    
    def get_count():
        return count
    
    return increment, decrement, get_count

# Each counter is independent
counter1_inc, counter1_dec, counter1_get = create_counter()
counter2_inc, counter2_dec, counter2_get = create_counter()

print(counter1_inc())  # 1
print(counter1_inc())  # 2
print(counter2_inc())  # 1 (separate counter)
```
**Use Cases:**
- Creating stateful objects without classes
- Encapsulating internal state
- Avoiding global variables

---

### Example 9: Closures as Decorators
```python
def power_decorator(power):
    def decorator(func):
        def wrapper(x):
            result = func(x)
            return result ** power
        return wrapper
    return decorator

@power_decorator(2)
def square_result(x):
    return x

print(square_result(5))  # Returns 5² = 25
```
**Advanced Concept:**
- Decorators use closures to wrap functions
- Modify behavior without changing original function
- Essential pattern in modern Python

---

### Example 10: Closure Introspection
```python
def make_adder(x):
    def adder(y):
        return x + y
    return adder

add_5 = make_adder(5)

# Accessing closure internals
print(add_5.__closure__)  # Shows the closure cells
print(add_5.__closure__[0].cell_contents)  # Shows value: 5
print(add_5(10))  # Output: 15
```
**Understanding Closure Internals:**
- `__closure__`: Tuple of cell objects containing enclosed variables
- `cell_contents`: Actual value stored in the closure
- Used for debugging and understanding closure behavior

---

## Comparison: Global vs Nonlocal vs Local

| Keyword | Scope | Usage | Example |
|---------|-------|-------|---------|
| (none) | Local | Default - creates local variable | `x = 10` |
| `global` | Global | Modify module-level variable | `global x; x += 1` |
| `nonlocal` | Enclosing | Modify outer function variable | `nonlocal x; x += 1` |

---

## Common Closure Patterns

### Pattern 1: Data Encapsulation
```python
def create_person(name, age):
    def get_name():
        return name
    def get_age():
        return age
    return {'get_name': get_name, 'get_age': get_age}
```

### Pattern 2: Configuration Storage
```python
def create_config(api_key):
    def request(endpoint):
        # Uses api_key from closure
        return f"GET {endpoint} with key {api_key}"
    return request
```

### Pattern 3: Lazy Evaluation
```python
def lazy_multiply(a):
    def multiply_by(b):
        return a * b
    return multiply_by
```

---

## Best Practices

✅ **DO:**
- Use closures to avoid global variables
- Use `nonlocal` consciously for state management
- Document closure dependencies
- Keep closures simple and focused

❌ **DON'T:**
- Overuse global variables
- Create overly complex nested functions
- Modify global state unexpectedly
- Use confusing scope patterns

---

## When to Use Closures

1. **Function Factories** - Create customized functions
2. **Decorators** - Wrap and modify functions
3. **Callbacks** - Store context for later execution
4. **Data Encapsulation** - Hide private data
5. **Event Handlers** - Maintain state across events

---

## Debugging Scope Issues

```python
# Problem: Unexpected UnboundLocalError
def modify_list():
    items = [1, 2, 3]  # Local variable
    items += [4]       # This works - modifying mutable object
    return items

# Problem: Trying to modify int without declaring
def modify_counter():
    counter = 0
    counter += 1  # UnboundLocalError - counter is referenced before assignment!
    return counter
# Solution: Use nonlocal if inside nested function, or global if needed
```

---

## Summary

**Scopes** determine where variables can be accessed:
- Local, Enclosing, Global, Built-in (LEGB)

**Closures** are functions that capture and remember variables from their creation context:
- Powerful for encapsulation
- Foundation for decorators
- Alternative to classes for simple state management

Master scopes and closures to write:
- Cleaner code without globals
- Elegant decorators and wrappers
- Efficient function factories
- Better organized programs
