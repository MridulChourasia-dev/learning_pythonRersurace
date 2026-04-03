# ITERATION TOOLS - Complete Guide

## Folder Overview
This folder is dedicated to advanced **iteration tools and techniques** in Python - essential utilities for efficiently working with sequences and data collections.

---

## What are Iteration Tools?

**Iteration tools** are built-in Python functions and techniques that make working with loops, sequences, and data processing more efficient, readable, and Pythonic.

---

## Essential Iteration Tools

### 1. **range()** - Generate Sequence of Numbers
```python
range(start, stop, step)
```

**Examples:**
```python
# Basic countdown
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# With start and stop
for i in range(2, 8):
    print(i)  # 2, 3, 4, 5, 6, 7

# With step
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# Reverse counting
for i in range(5, 0, -1):
    print(i)  # 5, 4, 3, 2, 1
```

**Use Cases:**
- Loop exactly N times
- Generate number sequences
- Create indices for lists

---

### 2. **enumerate()** - Get Index and Value
```python
enumerate(sequence, start=0)
```

**Purpose:** Get both the index and value of each element

**Examples:**
```python
# Basic enumeration
fruits = ["apple", "banana", "orange"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
# Output:
# 0: apple
# 1: banana
# 2: orange

# Start counting from 1
for count, fruit in enumerate(fruits, start=1):
    print(f"{count}. {fruit}")
# Output:
# 1. apple
# 2. banana
# 3. orange
```

**Use Cases:**
- Need both index and value
- Track positions in a list
- Display numbered lists

---

### 3. **zip()** - Combine Multiple Sequences
```python
zip(iterable1, iterable2, ...)
```

**Purpose:** Iterate through multiple sequences together

**Examples:**
```python
# Parallel iteration
names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
ages = [20, 21, 19]

for name, score, age in zip(names, scores, ages):
    print(f"{name}: {score} points, age {age}")
# Output:
# Alice: 85 points, age 20
# Bob: 92 points, age 21
# Charlie: 78 points, age 19

# Creating dictionary from lists
keys = ["a", "b", "c"]
values = [1, 2, 3]
my_dict = dict(zip(keys, values))
print(my_dict)  # {'a': 1, 'b': 2, 'c': 3}
```

**Use Cases:**
- Process parallel sequences
- Combine lists into dictionaries
- Unpacking paired data

---

### 4. **map()** - Apply Function to Each Element
```python
map(function, iterable)
```

**Purpose:** Transform each element using a function

**Examples:**
```python
# Convert strings to integers
numbers_str = ["1", "2", "3", "4"]
numbers = list(map(int, numbers_str))
print(numbers)  # [1, 2, 3, 4]

# Square numbers
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# Apply function to multiple lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]
sums = list(map(lambda x, y: x + y, list1, list2))
print(sums)  # [5, 7, 9]
```

**Use Cases:**
- Transform data types
- Apply calculations to all elements
- Process multiple sequences together

---

### 5. **filter()** - Select Matching Elements
```python
filter(function, iterable)
```

**Purpose:** Keep only elements that match a condition

**Examples:**
```python
# Keep positive numbers
numbers = [1, -2, 3, -4, 5, -6]
positive = list(filter(lambda x: x > 0, numbers))
print(positive)  # [1, 3, 5]

# Filter with custom function
def is_even(n):
    return n % 2 == 0

numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(is_even, numbers))
print(evens)  # [2, 4, 6]
```

**Use Cases:**
- Remove unwanted elements
- Select based on condition
- Data cleaning and filtering

---

### 6. **sorted()** - Sort Sequences
```python
sorted(iterable, key=None, reverse=False)
```

**Examples:**
```python
# Basic sorting
numbers = [5, 2, 8, 1, 9]
sorted_numbers = sorted(numbers)
print(sorted_numbers)  # [1, 2, 5, 8, 9]

# Reverse sorting
sorted_desc = sorted(numbers, reverse=True)
print(sorted_desc)  # [9, 8, 5, 2, 1]

# Sort strings by length
words = ["python", "java", "go", "rust"]
by_length = sorted(words, key=len)
print(by_length)  # ['go', 'java', 'rust', 'python']

# Sort dictionaries
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78}
]
by_score = sorted(students, key=lambda x: x["score"], reverse=True)
for s in by_score:
    print(f"{s['name']}: {s['score']}")
```

**Use Cases:**
- Order data
- Find min/max by key
- Display sorted lists

---

### 7. **reversed()** - Reverse Sequences
```python
reversed(sequence)
```

**Examples:**
```python
# Reverse a list
numbers = [1, 2, 3, 4, 5]
reversed_list = list(reversed(numbers))
print(reversed_list)  # [5, 4, 3, 2, 1]

# Reverse a string
text = "hello"
reversed_text = "".join(reversed(text))
print(reversed_text)  # "olleh"

# Using slice notation (more common)
reversed_text = text[::-1]
print(reversed_text)  # "olleh"
```

**Use Cases:**
- Reverse order of elements
- Backward iteration
- Palindrome checking

---

### 8. **List Comprehension** - Concise List Creation
```python
[expression for item in iterable if condition]
```

**Examples:**
```python
# Square numbers
squares = [x**2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# Filter and transform
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_squares = [x**2 for x in numbers if x % 2 == 0]
print(even_squares)  # [4, 16, 36, 64, 100]

# Nested list comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [item for row in matrix for item in row]
print(flattened)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# String manipulation
words = ["hello", "world", "python"]
upper_words = [word.upper() for word in words]
print(upper_words)  # ['HELLO', 'WORLD', 'PYTHON']
```

**Advantages:**
- More readable than Traditional loops
- More efficient than map() and filter()
- Pythonic way to create lists

---

### 9. **Dictionary and Set Comprehensions**
```python
# Dictionary comprehension
{key: value for item in iterable if condition}

# Set comprehension
{expression for item in iterable if condition}
```

**Examples:**
```python
# Create dictionary from list
words = ["apple", "banana", "cherry"]
word_lengths = {word: len(word) for word in words}
print(word_lengths)
# {'apple': 5, 'banana': 6, 'cherry': 6}

# Filter dictionary
scores = {"Alice": 85, "Bob": 92, "Charlie": 78}
passing = {name: score for name, score in scores.items() if score >= 80}
print(passing)
# {'Alice': 85, 'Bob': 92}

# Set comprehension (unique even numbers)
numbers = [1, 2, 2, 3, 3, 4, 4, 5]
unique_evens = {x for x in numbers if x % 2 == 0}
print(unique_evens)  # {2, 4}
```

---

### 10. **itertools Module** - Advanced Iteration
```python
from itertools import combinations, permutations, product, chain
```

**Common Functions:**
```python
from itertools import combinations, permutations, chain

# Combinations (order doesn't matter)
items = ['a', 'b', 'c']
combos = list(combinations(items, 2))
print(combos)  # [('a', 'b'), ('a', 'c'), ('b', 'c')]

# Permutations (order matters)
perms = list(permutations(items, 2))
print(perms)  # [('a', 'b'), ('a', 'c'), ('b', 'a'), ('b', 'c'), ...]

# Chain multiple iterables
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list(chain(list1, list2))
print(combined)  # [1, 2, 3, 4, 5, 6]
```

---

## Comparison: map() vs filter() vs List Comprehension

| Method | Syntax | When to Use | Readability |
|--------|--------|------------|-------------|
| **map()** | `map(func, list)` | Transform elements | Moderate |
| **filter()** | `filter(func, list)` | Select elements | Moderate |
| **Comprehension** | `[x for x in list if cond]` | Transform/Filter | Excellent |

**Recommendation:** Prefer list comprehensions for Python - more Pythonic and readable!

---

## Performance Comparison

```python
import timeit

numbers = list(range(1000))

# Time comparison for filtering even numbers
# List comprehension (fastest)
time1 = timeit.timeit('[x for x in numbers if x % 2 == 0]', 
                      'numbers = list(range(1000))', number=10000)

# filter() with lambda
time2 = timeit.timeit('list(filter(lambda x: x % 2 == 0, numbers))', 
                      'numbers = list(range(1000))', number=10000)

# Traditional loop
time3 = timeit.timeit('''
result = []
for x in numbers:
    if x % 2 == 0:
        result.append(x)
''', 'numbers = list(range(1000))', number=10000)

print(f"List comprehension: {time1}")
print(f"filter(): {time2}")
print(f"Traditional loop: {time3}")
```

**Result:** List comprehensions are typically fastest!

---

## Practical Examples

### Example 1: Data Processing Pipeline
```python
# Raw data
sales_data = ["Alice:100", "Bob:150", "Charlie:75", "David:200"]

# Parse and process
result = [
    {"name": name, "amount": int(amount)}
    for item in sales_data
    for name, amount in [item.split(":")]
]

# Filter high sales
high_sales = [
    item for item in result
    if item["amount"] > 100
]

print(high_sales)
```

### Example 2: Data Transformation
```python
# Convert CSV data
data = """
Name,Age,Score
Alice,20,85
Bob,21,92
Charlie,19,78
"""

lines = data.strip().split('\n')
headers = lines[0].split(',')
records = [
    dict(zip(headers, line.split(',')))
    for line in lines[1:]
]

print(records)
```

---

## Best Practices

✅ **DO:**
- Use list comprehensions for list creation
- Use `map()` for simple transformations
- Use `filter()` for simple filtering
- Use `enumerate()` when you need indices
- Use `zip()` for parallel iteration
- Use `sorted()` with key argument

❌ **DON'T:**
- Use `map()` and `filter()` with complex logic
- Overuse nested comprehensions
- Forget to convert generator results to lists
- Use iteration tools if traditional loops are clearer

---

## Summary

Python's iteration tools include:

1. **Sequence Iteration:**
   - `range()` - Generate numbers
   - `enumerate()` - Index and value
   - `zip()` - Parallel iteration
   - `reversed()` - Reverse order

2. **Transformations:**
   - `map()` - Apply function to elements
   - `filter()` - Select matching elements
   - List comprehensions - Most Pythonic way

3. **Sorting:**
   - `sorted()` - Sort with custom keys

4. **Advanced:**
   - `itertools` module for combinations, permutations
   - Dictionary/Set comprehensions

**Master iteration tools** to write:
- Cleaner, more readable code
- Faster, more efficient programs
- More Pythonic solutions
- Elegant data transformations
