# Day 2 – Python Conditions, Loops, Functions & Student Result Management System

## 1. Learning Objectives

By the end of Day 2, I learned:

- Conditional statements: `if`, `elif`, `else`
- Comparison operators
- Logical operators: `and`, `or`, `not`
- Loops: `for` and `while`
- Loop control: `break` and `continue`
- Functions and parameters
- Arguments and return values
- Default parameters
- Lists and tuples
- `append()`, `sum()`, `len()`, and `zip()`
- Function decomposition
- The `main()` function and main guard
- Building a complete program using smaller functions

---

## 2. Conditional Statements

Conditional statements allow a program to make decisions.

### if

Executes a block when a condition is True.

```python
age = 20

if age >= 18:
    print("Eligible")
```

### if-else

Chooses between two possible paths.

```python
marks = 35

if marks >= 40:
    print("Pass")
else:
    print("Fail")
```

### if-elif-else

Checks multiple conditions in order. The first True condition executes.

```python
marks = 85

if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 40:
    print("D")
else:
    print("F")
```

**Important insight:** Python checks conditions from top to bottom. Once a condition is True, the remaining branches are skipped.

---

## 3. Comparison Operators

Comparison operators compare two values and return either `True` or `False`.

| Operator | Meaning | Example |
|---|---|---|
| `==` | Equal to | `5 == 5` → True |
| `!=` | Not equal to | `5 != 3` → True |
| `>` | Greater than | `8 > 5` → True |
| `<` | Less than | `3 < 5` → True |
| `>=` | Greater than or equal to | `5 >= 5` → True |
| `<=` | Less than or equal to | `4 <= 5` → True |

Remember:

- `=` assigns a value.
- `==` compares two values.

---

## 4. Logical Operators

Logical operators combine or reverse conditions.

### AND

Returns True only when both conditions are True.

```python
age = 22
has_id = True

if age >= 18 and has_id:
    print("Allowed")
```

### OR

Returns True when at least one condition is True.

```python
is_admin = False
is_manager = True

if is_admin or is_manager:
    print("Access granted")
```

### NOT

Reverses a Boolean value.

```python
is_logged_in = False

if not is_logged_in:
    print("Login required")
```

| Expression | Result |
|---|---|
| `not True` | False |
| `not False` | True |

**Key insight:** `not` reverses the result of a condition. It does not mean "check whether the variable is absent."

---

## 5. Loops

Loops execute a block of code repeatedly.

### for loop

Use a `for` loop when iterating through a sequence or collection.

```python
subjects = ["Maths", "Science", "English"]

for subject in subjects:
    print(subject)
```

### range()

`range()` generates a sequence of integers.

```python
for i in range(1, 5):
    print(i)
```

Output:

```text
1
2
3
4
```

Important: The ending value is excluded.

Common forms:

```python
range(5)          # 0, 1, 2, 3, 4
range(1, 5)       # 1, 2, 3, 4
range(1, 10, 2)   # 1, 3, 5, 7, 9
```

### while loop

Use a `while` loop when repetition depends on a condition.

```python
count = 1

while count <= 3:
    print(count)
    count += 1
```

### break

Immediately exits the nearest loop.

```python
for number in range(1, 6):
    if number == 3:
        break

    print(number)
```

Output:

```text
1
2
```

### continue

Skips the current iteration and moves to the next iteration.

```python
for number in range(1, 6):
    if number == 3:
        continue

    print(number)
```

Output:

```text
1
2
4
5
```

**Key differences:**

- `break` → exits the loop.
- `continue` → skips the current iteration.
- `return` → exits the entire function.

---

## 6. Functions

A function is a reusable block of code designed to perform a specific task.

### Defining and calling a function

```python
def greet():
    print("Hello")

greet()
```

Important: Defining a function does not execute it. Calling the function executes it.

### Parameters and arguments

```python
def greet(name):
    print("Hello", name)

greet("Karthikeyan")
```

- `name` is a parameter.
- `"Karthikeyan"` is an argument.

### Return vs print

`print()` displays information.

`return` sends a value back to the caller.

```python
def calculate_average(a, b):
    return (a + b) / 2

average = calculate_average(80, 90)
print(average)
```

**Important insights:**

- Use `return` when another part of the program needs the result.
- `print()` is mainly for displaying information.
- A function without an explicit return statement returns `None`.
- `return` ends the function immediately.

### Default parameters

A default parameter has a value that is used when no argument is supplied.

```python
def is_pass(marks, pass_mark=40):
    return marks >= pass_mark

print(is_pass(50))      # True
print(is_pass(35))      # False
print(is_pass(35, 30))  # True
```

---

## 7. Lists and Tuples

### List

A list stores multiple values in one variable.

```python
marks_list = [90, 85, 95]
```

Lists are mutable, meaning their contents can be changed.

### append()

Adds an item to the end of a list.

```python
marks_list = []

marks_list.append(90)
marks_list.append(85)

print(marks_list)
```

Output:

```text
[90, 85]
```

### sum() and len()

```python
marks_list = [90, 80, 70]

total = sum(marks_list)
count = len(marks_list)

average = total / count

print(average)
```

- `sum()` calculates the total.
- `len()` calculates the number of elements.

### Tuple

A tuple stores multiple values and is immutable.

```python
student = ("Arun", [90, 85, 95])
```

In this project, each student record is stored as a tuple containing the student's name and marks list.

### List of tuples

```python
results = []

results.append(("Arun", [90, 85, 95]))
results.append(("Bala", [80, 75, 90]))
```

The structure is:

```text
results
  ├── ("Arun", [90, 85, 95])
  └── ("Bala", [80, 75, 90])
```

---

## 8. The zip() Function

`zip()` combines corresponding elements from multiple iterables.

```python
subjects = ["Maths", "Science", "English"]
marks = [90, 85, 95]

for subject, mark in zip(subjects, marks):
    print(subject, mark)
```

Output:

```text
Maths 90
Science 85
English 95
```

**Key insight:** `zip()` pairs items based on their positions. It stops when the shortest iterable is exhausted.

---

## 9. Function Decomposition

Function decomposition means dividing a large program into smaller functions, each responsible for one task.

Instead of writing the entire program in one large block, we create separate functions.

Our project uses:

| Function | Responsibility |
|---|---|
| `read_marks()` | Collect and validate marks |
| `calculate_average()` | Calculate average marks |
| `assign_grade()` | Assign a grade |
| `is_pass()` | Determine PASS or FAIL |
| `print_report()` | Display an individual report |
| `print_class_summary()` | Display class statistics |
| `main()` | Control the complete program |

**Why is this useful?**

- Easier to understand.
- Easier to test.
- Easier to debug.
- Reusable code.
- Each function has a clear responsibility.

---

## 10. Project – Student Result Management System

### Project objective

Build a Python program that collects student marks, calculates results, assigns grades, and generates class statistics.

### Subjects

```python
SUBJECTS = ["Maths", "Science", "English"]
```

Uppercase names are commonly used for constants.

### Mark validation

```python
def read_marks(subject):
    while True:
        marks = float(input(f"Enter {subject} marks (0-100): "))

        if 0 <= marks <= 100:
            return marks

        print("Invalid marks. Try again.")
```

Important concepts:

- `input()` receives user input as a string.
- `float()` converts the input into a floating-point number.
- `while True` keeps asking until a valid mark is entered.
- `0 <= marks <= 100` checks both boundaries.
- `return marks` sends the valid mark back and exits the function.

**Current limitation:** Entering non-numeric input such as `abc` raises a `ValueError`. Handling this exception is a future improvement.

### Average calculation

```python
def calculate_average(marks_list):
    return sum(marks_list) / len(marks_list)
```

### Grade assignment

```python
def assign_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"
```

### PASS or FAIL

```python
def is_pass(marks_list, pass_mark=40):
    for marks in marks_list:
        if marks < pass_mark:
            return False

    return True
```

**Important insight:** A student passes only if every subject mark is at least 40.

The function returns `False` immediately when it finds a subject below the pass mark. If the loop finishes without finding one, it returns `True`.

### Individual report

The report function combines other functions:

```python
def print_report(name, subjects, marks_list):
    average = calculate_average(marks_list)
    grade = assign_grade(average)
    result = is_pass(marks_list)

    print(f"Student Name: {name}")

    for subject, marks in zip(subjects, marks_list):
        print(f"{subject}: {marks:.2f}")

    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")
    print(f"Result: {'PASS' if result else 'FAIL'}")
```

### Class summary

The class summary calculates the class average and identifies the topper.

Important variables:

- `total_average` stores the sum of student averages.
- `topper_name` stores the topper's name.
- `topper_average` stores the highest average found so far.
- `len(results)` gives the number of students.

### Main function

The `main()` function controls the complete application.

Its responsibilities:

1. Create an empty results list.
2. Ask for a student name.
3. Stop when the user enters `quit`.
4. Collect marks for each subject.
5. Store each student's record.
6. Print the student's report.
7. Print the class summary after the input loop ends.

### Main guard

```python
if __name__ == "__main__":
    main()
```

This ensures `main()` runs when the Python file is executed directly.

---

## 11. Important Program Execution Flow

```text
Program starts
     |
     v
main()
     |
     v
Ask for student name
     |
     v
Is name "quit"?
   /       \
 Yes       No
  |         |
  v         v
Exit loop  Collect subject marks
              |
              v
         Validate marks
              |
              v
         Store student record
              |
              v
         Generate report
              |
              v
         Ask next student
              |
              v
         Class summary
              |
              v
          Program ends
```

---

## 12. Common Mistakes and Lessons

### Mistake 1: Defining a function but not calling it

```python
def greet():
    print("Hello")
```

Nothing is printed until `greet()` is called.

### Mistake 2: Case sensitivity

```python
Subjects = ["Maths"]
print(subjects)
```

This causes a `NameError` because `Subjects` and `subjects` are different names.

### Mistake 3: Confusing return and print

```python
def calculate(a, b):
    print(a + b)
```

This displays the result but does not return it.

Use `return` when the calling code needs the result.

### Mistake 4: Infinite loops

A `while` loop needs a condition that can eventually become False, or an exit using `break` or `return`.

### Mistake 5: Using recursion unnecessarily

For repeated user input, a `while` loop is more suitable than calling the same function again recursively.

### Mistake 6: Incorrect grade condition order

Check higher grade boundaries first. Otherwise, a lower threshold could match before the intended higher grade.

---

## 13. Testing Checklist

Test the following cases manually:

| Test | Input / Condition | Expected result |
|---|---|---|
| Valid marks | 80 | Accepted |
| Minimum marks | 0 | Accepted |
| Maximum marks | 100 | Accepted |
| Invalid marks | 105 | Rejected and asked again |
| Invalid marks | -5 | Rejected and asked again |
| Grade A | Average 90 | A |
| Grade B | Average 75 | B |
| Grade C | Average 60 | C |
| Grade D | Average 40 | D |
| Grade F | Average below 40 | F |
| PASS | Every subject >= 40 | PASS |
| FAIL | Any subject < 40 | FAIL |
| Empty class | No student records | No student records found |

---

## 14. Key Takeaways

1. Conditions help programs make decisions.
2. Loops repeat instructions.
3. `break` exits a loop, while `continue` skips an iteration.
4. Functions make code reusable and organized.
5. `return` sends a result back to the caller.
6. Default parameters provide fallback values.
7. Lists store collections of values.
8. Tuples group related values.
9. `zip()` pairs corresponding elements.
10. Function decomposition makes large programs easier to manage.
11. The main guard controls direct execution of a Python file.

---

## 15. Future Revision Questions

Try answering these without looking at the notes.

1. What is the difference between `=` and `==`?
2. What is the difference between `and`, `or`, and `not`?
3. What is the difference between a `for` loop and a `while` loop?
4. What is the difference between `break`, `continue`, and `return`?
5. What happens when a function has no explicit return statement?
6. What is the difference between a parameter and an argument?
7. Why do we use default parameters?
8. What is the difference between a list and a tuple?
9. How does `zip()` work?
10. Why do we divide a large program into smaller functions?
11. Why does `read_marks()` use `while True`?
12. Why does `is_pass()` return `False` immediately when it finds a mark below 40?
13. What is the purpose of `main()`?
14. What does the main guard do?
15. Explain the complete execution flow of the student result management system.

---

## 16. Project Files

```text
ai_engineering/
│
├── Day_1/
│   └── marks_calculator.py
│
└── Day_2/
    ├── student_results.py
    └── README.md
```

### How to run

```bash
python student_results.py
```

### Day 2 Completion Goal

Build a complete function-based student result management system and understand how conditions, loops, functions, lists, tuples, and data flow work together.

**Learning principle:** Understand the logic first. Write the code yourself. Test it. Explain why each function exists. Then move to the next day.
