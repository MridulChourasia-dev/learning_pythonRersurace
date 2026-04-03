# LOOP PROBLEMS - Complete Guide

## Folder Overview
This folder contains **10 comprehensive examples** demonstrating Python **loops** - essential for repeating code without duplication and processing collections of data.

---

## What are Loops?

**Loops** allow you to execute the same block of code multiple times. They're essential for:
- Iterating through collections (lists, strings, dictionaries)
- Repeating operations a specific number of times
- Processing large amounts of data
- Avoiding code duplication

---

## Types of Loops in Python

### 1. **for Loop** - Iterate a Fixed Number of Times
```python
for variable in sequence:
    # Code runs for each item in sequence
```

**Use Cases:**
- Iterating through lists, tuples, strings
- Running code exactly N times
- Processing each element in a collection

**Examples:**
```python
# Iterate through a list
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)

# Iterate N times using range()
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# Iterate with index
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
```

---

### 2. **while Loop** - Loop While Condition is True
```python
while condition:
    # Code runs as long as condition is True
    # Must eventually make condition False!
```

**Use Cases:**
- Unknown number of iterations
- User input validation
- Event-driven loops

**Example:**
```python
count = 0
while count < 5:
    print(count)
    count += 1  # Important: must eventually make condition False
```

---

### 3. **Loop Control Statements**

#### **break** - Exit Loop Immediately
```python
for i in range(10):
    if i == 5:
        break  # Exit loop when i equals 5
    print(i)  # Prints 0, 1, 2, 3, 4
```

#### **continue** - Skip Current Iteration
```python
for i in range(5):
    if i == 2:
        continue  # Skip iteration when i equals 2
    print(i)  # Prints 0, 1, 3, 4
```

#### **else** - Code After Loop (if not broken)
```python
for i in range(5):
    if i == 10:
        break
else:
    print("Loop completed normally")  # Runs because break wasn't called
```

---

## File-by-File Breakdown

### `01_solution.py` - Count Positive Numbers
```python
numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]
positive_count = 0

for num in numbers:
    if num > 0:
        positive_count += 1

print("Final count of positive numbers is:", positive_count)
# Output: 6
```

**Concepts:**
- Iterating through a list with `for`
- Conditional check inside loop
- Accumulating a counter
- Pattern: Count matching elements

---

### `02_solution.py` - Sum of Numbers
**Concepts:**
- Accumulating values
- Adding to a total
- `+=` operator

**Example Code:**
```python
numbers = [10, 20, 30, 40, 50]
total = 0

for num in numbers:
    total += num

print("Sum:", total)  # Output: 150
```

---

### `03_solution.py` - Multiplication Table
**Concepts:**
- Nested loops (loop inside loop)
- Multiple iterations
- Pattern generation

**Example Code:**
```python
num = 5

for i in range(1, 11):
    print(f"{num} × {i} = {num * i}")

# Output:
# 5 × 1 = 5
# 5 × 2 = 10
# ...
# 5 × 10 = 50
```

---

### `04_solution.py` - Find Maximum Value
**Concepts:**
- Comparison in loops
- Tracking maximum
- Conditional updates

**Example Code:**
```python
numbers = [23, 45, 12, 89, 56]
max_number = numbers[0]

for num in numbers:
    if num > max_number:
        max_number = num

print("Maximum:", max_number)  # Output: 89
```

**Note:** Python has built-in `max()` function, but understanding the logic is important!

---

### `05_solution.py` - Reverse a String/List
**Concepts:**
- Loop control
- String/list manipulation
- Building results

**Example Code:**
```python
text = "hello"
reversed_text = ""

for char in text:
    reversed_text = char + reversed_text

print(reversed_text)  # Output: "olleh"
```

**Better Method:**
```python
reversed_text = text[::-1]  # Python slicing
```

---

### `06_solution.py` - Check if Number is Prime
**Concepts:**
- Break statement
- Mathematical logic
- Loop optimization

**Example Code:**
```python
num = 17
is_prime = True

for i in range(2, num):
    if num % i == 0:
        is_prime = False
        break  # Exit early if divisor found

if is_prime:
    print(f"{num} is prime")
else:
    print(f"{num} is not prime")
```

---

### `07_solution.py` - Nested Loops (Pattern Generation)
**Concepts:**
- Loop within loop
- Pattern creation
- Multiple iterations

**Example Code:**
```python
# Print a rectangle pattern
for i in range(3):
    for j in range(4):
        print("*", end="")
    print()  # New line

# Output:
# ****
# ****
# ****
```

---

### `08_solution.py` - Count Occurrences
**Concepts:**
- Counting with conditions
- Searching through data
- Accumulation

**Example Code:**
```python
numbers = [1, 2, 2, 3, 2, 4, 2, 5]
target = 2
count = 0

for num in numbers:
    if num == target:
        count += 1

print(f"{target} appears {count} times")  # Output: 4
```

---

### `09_solution.py` - Average Calculator
**Concepts:**
- Sum and count together
- Division in loops
- Aggregate calculations

**Example Code:**
```python
numbers = [10, 20, 30, 40, 50]
total = 0
count = 0

for num in numbers:
    total += num
    count += 1

average = total / count
print("Average:", average)  # Output: 30.0
```

**Better Method:**
```python
average = sum(numbers) / len(numbers)
```

---

### `10_solution.py` - Filtering Elements
**Concepts:**
- Selecting matching elements
- Building new list
- Conditional iteration

**Example Code:**
```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print(even_numbers)  # Output: [2, 4, 6, 8, 10]
```

**Better Method (List Comprehension):**
```python
even_numbers = [num for num in numbers if num % 2 == 0]
```

---

## Loop Patterns

### Pattern 1: Iterate and Accumulate
```python
total = 0
for item in items:
    total += item
```

### Pattern 2: Search and Find
```python
for item in items:
    if item == target:
        print("Found!")
        break
```

### Pattern 3: Transform Elements
```python
new_list = []
for item in items:
    new_list.append(transform(item))
```

### Pattern 4: Count Matches
```python
count = 0
for item in items:
    if condition(item):
        count += 1
```

### Pattern 5: Nested Iteration
```python
for row in matrix:
    for item in row:
        # Process item
```

---

## for vs while Loop

| Aspect | for | while |
|--------|-----|-------|
| **When to use** | Known iterations | Unknown iterations |
| **Syntax** | `for x in sequence:` | `while condition:` |
| **Iterations** | Fixed | Dynamic |
| **Common use** | Processing lists | User input validation |
| **Example** | Iterate through list | Game loop |

---

## Common Loop Mistakes

### Mistake 1: Infinite Loop
```python
# Wrong - condition never becomes False
while True:
    print("This loops forever!")

# Correct - condition must eventually become False
count = 0
while count < 5:
    print(count)
    count += 1
```

### Mistake 2: Off-by-One Error
```python
# Wrong - range(5) gives 0-4, missing 5
numbers = range(5)  # [0, 1, 2, 3, 4]

# Correct - use range(6) to include 5
numbers = range(6)  # [0, 1, 2, 3, 4, 5]
```

### Mistake 3: Modifying List While Iterating
```python
# Wrong - modifying list while looping causes issues
items = [1, 2, 3, 4, 5]
for item in items:
    if item == 3:
        items.remove(item)  # Dangerous!

# Correct - iterate over copy or create new list
items = [item for item in items if item != 3]
```

---

## Loop Optimization Tips

### 1. **Use Built-in Functions**
```python
# Instead of manual loop
max_value = max(numbers)
sum_value = sum(numbers)
count_value = len(numbers)
```

### 2. **Use List Comprehension**
```python
# Instead of manual loop
squared = [x**2 for x in numbers]
evens = [x for x in numbers if x % 2 == 0]
```

### 3. **Use enumerate() for Index**
```python
# Instead of manual indexing
for index, item in enumerate(items):
    print(f"{index}: {item}")
```

### 4. **Use zip() for Parallel Iteration**
```python
# Instead of manual parallel iteration
names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
for name, score in zip(names, scores):
    print(f"{name}: {score}")
```

---

## Complex Loop Examples

### Example 1: Nested Loop with Print
```python
# Print pyramid pattern
for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()

# Output:
# *
# **
# ***
# ****
# *****
```

### Example 2: Loop with Multiple Conditions
```python
# Find even numbers less than 50
for i in range(100):
    if i % 2 == 0 and i < 50:
        print(i)
```

### Example 3: Using break and continue
```python
for i in range(10):
    if i == 2:
        continue  # Skip 2
    if i == 7:
        break     # Stop at 7
    print(i)  # Prints: 0, 1, 3, 4, 5, 6
```

---

## Best Practices

✅ **DO:**
- Use `for` loops for known iterations
- Use `while` loops for conditional iterations
- Use `break` to exit early when needed
- Use `continue` to skip unnecessary iterations
- Use built-in functions when available
- Use list comprehensions for simple transformations
- Keep loops simple and readable

❌ **DON'T:**
- Create infinite loops by mistake
- Modify lists while iterating
- Nest loops too deeply (hard to read)
- Use loop variables after the loop (unclear scope)
- Ignore Python's built-in functions

---

## Learning Path

1. **Start:** `01_solution.py` - Basic counting
2. **Progress:** `02_solution.py` - Accumulation
3. **Practice:** `03_solution.py` - Nested loops
4. **Advanced:** `06_solution.py` - Complex logic (Prime checking)

---

## Summary

**Loops** are fundamental for:
- Processing collections without repetition
- Performing calculations across datasets
- Building patterns and generating output
- Automating repetitive tasks

**Key Takeaways:**
- `for` loops for fixed iterations
- `while` loops for conditional iterations
- `break` to exit early
- `continue` to skip iterations
- Use built-in functions and list comprehensions
- Avoid modifying collections while iterating

Master loops to solve real-world programming problems efficiently!
