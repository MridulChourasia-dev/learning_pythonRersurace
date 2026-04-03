# ===================================
# SCOPES AND CLOSURES IN PYTHON
# ===================================

# 1. GLOBAL SCOPE
global_variable = "I am global"

def example_global_scope():
    """Accessing global variable"""
    print(f"Global variable: {global_variable}")

example_global_scope()
print("\n" + "="*50 + "\n")


# 2. LOCAL SCOPE
def example_local_scope():
    """Variables defined inside function are local"""
    local_variable = "I am local"
    print(f"Local variable: {local_variable}")
    # local_variable is only accessible inside this function

example_local_scope()
print("\n" + "="*50 + "\n")


# 3. ENCLOSING SCOPE (Nested Functions)
def outer_function():
    """Outer function with enclosing scope"""
    enclosing_variable = "I am in enclosing scope"
    
    def inner_function():
        """Inner function can access enclosing scope"""
        print(f"From inner function: {enclosing_variable}")
    
    inner_function()
    print(f"From outer function: {enclosing_variable}")

outer_function()
print("\n" + "="*50 + "\n")


# 4. SCOPE RESOLUTION - LEGB Rule
# Local → Enclosing → Global → Built-in
x = "global x"

def function1():
    x = "function1 x"  # Local scope
    
    def function2():
        x = "function2 x"  # Local scope
        print(f"Inside function2: {x}")
    
    print(f"Inside function1: {x}")
    function2()

print(f"Global x: {x}")
function1()
print("\n" + "="*50 + "\n")


# 5. MODIFYING GLOBAL VARIABLES
counter = 0

def increment_global():
    """Modifying global variable using 'global' keyword"""
    global counter
    counter += 1
    print(f"Counter: {counter}")

increment_global()
increment_global()
increment_global()
print("\n" + "="*50 + "\n")


# 6. NONLOCAL SCOPE - Modifying enclosing scope
def outer():
    """Outer function with enclosing variable"""
    count = 0
    
    def inner():
        """Inner function modifying enclosing scope using 'nonlocal'"""
        nonlocal count
        count += 1
        print(f"Count: {count}")
    
    inner()
    inner()
    inner()
    print(f"Final count in outer: {count}")

outer()
print("\n" + "="*50 + "\n")


# 7. CLOSURES - Most Important Concept
# A closure is a function that remembers and accesses variables from its enclosing scope
def make_multiplier(factor):
    """Function that returns a closure"""
    def multiplier(number):
        return number * factor
    return multiplier

# Create closures
multiply_by_2 = make_multiplier(2)
multiply_by_5 = make_multiplier(5)

print("CLOSURES EXAMPLE:")
print(f"multiply_by_2(10) = {multiply_by_2(10)}")
print(f"multiply_by_5(10) = {multiply_by_5(10)}")
print("\n" + "="*50 + "\n")


# 8. CLOSURE WITH STATE (Counter)
def create_counter():
    """Closure that maintains state"""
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

# Create multiple independent counters
counter1_inc, counter1_dec, counter1_get = create_counter()
counter2_inc, counter2_dec, counter2_get = create_counter()

print("CLOSURE WITH STATE:")
print(f"Counter1: {counter1_inc()}, {counter1_inc()}, {counter1_inc()} → {counter1_get()}")
print(f"Counter2: {counter2_inc()}, {counter2_inc()} → {counter2_get()}")
print(f"Counter1 again: {counter1_dec()} → {counter1_get()}")
print("\n" + "="*50 + "\n")


# 9. PRACTICAL CLOSURE - Function Decorator
def power_decorator(power):
    """Closure used as decorator factory"""
    def decorator(func):
        def wrapper(x):
            result = func(x)
            return result ** power
        return wrapper
    return decorator

@power_decorator(2)
def square_result(x):
    return x

@power_decorator(3)
def cube_result(x):
    return x

print("CLOSURE AS DECORATOR:")
print(f"square_result(5) = {square_result(5)}")  # 5² = 25
print(f"cube_result(5) = {cube_result(5)}")      # 5³ = 125
print("\n" + "="*50 + "\n")


# 10. ACCESSING CLOSURE VARIABLES
def make_adder(x):
    """Simple closure"""
    def adder(y):
        return x + y
    return adder

add_5 = make_adder(5)

# Access closure variables
print("CLOSURE INTROSPECTION:")
print(f"Closure function: {add_5}")
print(f"Closure cells: {add_5.__closure__}")
if add_5.__closure__:
    print(f"Enclosed variable value: {add_5.__closure__[0].cell_contents}")
print(f"Result: add_5(10) = {add_5(10)}")
