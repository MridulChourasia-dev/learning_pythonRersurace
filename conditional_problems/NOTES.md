# CONDITIONAL PROBLEMS - Complete Guide

## Folder Overview
This folder contains **4 examples** demonstrating Python **conditional statements** (if, elif, else) - the foundation of decision-making in programming.

---

## What are Conditionals?

**Conditionals** are statements that allow your program to make decisions based on conditions. They control the flow of execution by evaluating whether conditions are True or False.

---

## Conditional Statement Types

### 1. **Simple if Statement**
```python
if condition:
    # Code runs only if condition is True
```

**Example:**
```python
age = 18
if age >= 18:
    print("You are an adult")
```

---

### 2. **if-else Statement**
```python
if condition:
    # Runs if condition is True
else:
    # Runs if condition is False
```

**Example:**
```python
temperature = 25
if temperature > 20:
    print("It's warm")
else:
    print("It's cold")
```

---

### 3. **if-elif-else Statement**
```python
if condition1:
    # Runs if condition1 is True
elif condition2:
    # Runs if condition1 is False AND condition2 is True
elif condition3:
    # Runs if condition1 and condition2 are False AND condition3 is True
else:
    # Runs if all previous conditions are False
```

**Example:**
```python
score = 85
if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
else:
    grade = 'F'
print(grade)  # Output: B
```

---

## Comparison Operators

Used to create conditions:

| Operator | Meaning | Example |
|----------|---------|---------|
| `==` | Equal to | `x == 5` |
| `!=` | Not equal to | `x != 5` |
| `>` | Greater than | `x > 5` |
| `<` | Less than | `x < 5` |
| `>=` | Greater than or equal to | `x >= 5` |
| `<=` | Less than or equal to | `x <= 5` |

---

## Logical Operators

Combine multiple conditions:

| Operator | Meaning | Example |
|----------|---------|---------|
| `and` | Both conditions must be True | `age > 18 and age < 65` |
| `or` | At least one condition must be True | `day == "Saturday" or day == "Sunday"` |
| `not` | Reverses the condition | `not is_raining` |

---

## File-by-File Breakdown

### `01_solution.py` - Age Category Classification
```python
age = 24

if age > 13:
    print("Child")
elif age < 20:
    print("Teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior")
```

**Concepts:**
- Multiple `elif` branches
- Sequential condition checking
- Finding the correct category

**Logic Flow:**
1. Is age > 13? → Print "Child" (age 24, YES)
2. Is age < 20? → Print "Teenager" (age 24, NO - skip)
3. Is age < 60? → Print "Adult" (age 24, YES - execute)
4. Otherwise → Print "Senior"

**Output:** "Adult"

**Better Version (more logical):**
```python
if age <= 13:
    print("Child")
elif age < 20:
    print("Teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior")
```

---

### `02_solution.py` - Number Classification
**Focus:** Checking positive, negative, and zero

```python
number = -5

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
```

**Concepts:**
- Three mutually exclusive conditions
- Using `else` for default case
- Classification logic

---

### `03_solution.py` - Pass/Fail Determination
**Focus:** Simple binary decision

```python
score = 75
passing_score = 50

if score >= passing_score:
    print("Pass")
else:
    print("Fail")
```

**Concepts:**
- Simple if-else (binary decision)
- Comparing against a threshold
- Common in grading systems

---

### `04_solution.py` - Multiple Conditions with AND/OR
**Focus:** Combining conditions

```python
# Example 1: Using AND
age = 25
has_license = True

if age >= 18 and has_license:
    print("Can drive")
else:
    print("Cannot drive")

# Example 2: Using OR
is_weekend = True
is_holiday = False

if is_weekend or is_holiday:
    print("Day off")
else:
    print("Working day")
```

**Concepts:**
- **AND operator:** Both conditions must be True
- **OR operator:** At least one condition must be True
- Combining multiple conditions

---

## Decision-Making Flowchart

```
                 START
                   |
                   v
            Is condition True?
                 /    \
               YES     NO
              /         \
            /             \
      Execute        Check next
      if block       condition?
           |              |
           |              v
           |         More elif?
           |          /      \
           |        YES       NO
           |         |         |
           |       Check    Execute
           |       elif     else
           |         |       block
           |         |         |
            \        |        /
             \       |       /
              \      |      /
               \     |     /
                \    |    /
                 \   |   /
                  v  v  v
                  CONTINUE
                     |
                     v
                   END
```

---

## Common Patterns

### Pattern 1: Validation
```python
def is_valid_password(password):
    if len(password) < 8:
        return False
    if not any(char.isdigit() for char in password):
        return False
    if not any(char.isupper() for char in password):
        return False
    return True
```

### Pattern 2: Categorization
```python
def categorize_age(age):
    if age < 13:
        return "Child"
    elif age < 18:
        return "Teenager"
    elif age < 65:
        return "Adult"
    else:
        return "Senior"
```

### Pattern 3: Boundary Checking
```python
def is_in_range(value, min_val, max_val):
    if min_val <= value <= max_val:
        return True
    return False
    # Or simpler: return min_val <= value <= max_val
```

### Pattern 4: Status Checking
```python
def get_status(temperature):
    if temperature > 30:
        return "Hot"
    elif temperature > 20:
        return "Warm"
    elif temperature > 10:
        return "Cool"
    else:
        return "Cold"
```

---

## Best Practices

✅ **DO:**
- Check conditions from most specific to most general
- Use meaningful variable names
- Use meaningful condition names
- Comment complex conditions
- Test edge cases

❌ **DON'T:**
- Use `== True` or `== False` (just use the boolean)
- Nest too many if statements (use `and`/`or` instead)
- Leave conditions unexplained
- Forget to handle all cases

---

## Common Mistakes

### Mistake 1: Wrong Comparison Operator
```python
# Wrong - checking equality instead of greater than
if age == 18:  # Only true if age is exactly 18
    print("Adult")

# Correct
if age >= 18:  # True for 18, 19, 20, etc.
    print("Adult")
```

### Mistake 2: Using = instead of ==
```python
# Wrong - assignment instead of comparison
if age = 18:  # SyntaxError!
    print("Adult")

# Correct
if age == 18:
    print("Adult")
```

### Mistake 3: Forgetting elif
```python
# Wrong - inefficient, checks all conditions
if age > 18:
    print("Adult")
if age < 18:
    print("Child")
if age == 18:
    print("Eighteen")

# Correct - uses elif for clarity and efficiency
if age > 18:
    print("Adult")
elif age < 18:
    print("Child")
else:  # age == 18
    print("Eighteen")
```

### Mistake 4: Logic Errors
```python
# Wrong - age can't be both > 20 and < 20
if age > 20 and age < 20:
    print("This never executes")

# Correct - use OR when conditions are exclusive
if age < 20 or age > 20:
    print("Age is not 20")
```

---

## Practical Examples

### Example 1: Grade Calculator
```python
def calculate_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    else:
        return 'F'
```

### Example 2: Eligibility Checker
```python
def can_vote(age, is_citizen):
    if age >= 18 and is_citizen:
        return True
    else:
        return False
    # Or simply: return age >= 18 and is_citizen
```

### Example 3: Discount Calculator
```python
def calculate_discount(amount):
    if amount >= 1000:
        discount = amount * 0.20
    elif amount >= 500:
        discount = amount * 0.15
    elif amount >= 100:
        discount = amount * 0.10
    else:
        discount = 0
    return amount - discount
```

---

## Learning Path

1. **Start:** `01_solution.py` - Understand if-elif-else flow
2. **Progress:** `02_solution.py` - Classification logic
3. **Practice:** `03_solution.py` - Binary decisions
4. **Advanced:** `04_solution.py` - Combining conditions

---

## Summary

**Conditional statements** are essential for:
- **Decision Making:** Choose which code to execute
- **Control Flow:** Direct program execution
- **Validation:** Check inputs before processing
- **Error Handling:** Respond to different scenarios

**Key Takeaways:**
- Use `if` for single condition
- Use `if-else` for binary choices
- Use `if-elif-else` for multiple options
- Use `and`/`or` to combine conditions
- Always test edge cases and boundaries

Master conditionals to build intelligent, responsive programs!
