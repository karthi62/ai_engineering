# AI Engineering — Day 4
## Exceptions and Defensive Programming

**Day:** 04  
**Topic:** Exception Handling, Input Validation and Defensive Programming  
**Project:** Student Result Validation System  
**Main file:** `validators.py`

---

# 1. Learning Objectives

By the end of Day 4, we should understand:

1. What exceptions are and why they occur.
2. Difference between errors and exceptions in practical Python programming.
3. How to identify the correct exception type.
4. How `try`, `except`, `else` and `finally` work.
5. How to create custom exceptions.
6. How exception inheritance works.
7. How to read and understand tracebacks.
8. How exception propagation works.
9. How exception chaining works.
10. Defensive programming principles.
11. How to validate user input.
12. How to handle failures in AI applications.

# 2. What Is an Exception?

An exception is an event that interrupts the normal execution of a Python program.

Example:

```python
marks = int("hello")
```

Python cannot convert `"hello"` into an integer.

It raises:

```text
ValueError: invalid literal for int()
```

Exceptions allow applications to detect failures and respond appropriately.

# 3. Common Python Exceptions

| Exception | Meaning | Example |
|---|---|---|
| ValueError | Invalid value | `int("abc")` |
| TypeError | Incompatible types or operation | `10 + "5"` |
| KeyError | Missing dictionary key | `student["age"]` |
| IndexError | Invalid sequence index | `numbers[10]` |
| ZeroDivisionError | Division by zero | `10 / 0` |
| FileNotFoundError | File doesn't exist | `open("missing.txt")` |
| PermissionError | Insufficient permission | Accessing a protected file |
| AttributeError | Missing attribute | `"hello".append(1)` |
| NameError | Undefined variable | `print(total)` |
| ModuleNotFoundError | Module cannot be found | `import unknown_module` |

## How to identify the correct exception

Use this debugging process:

1. Identify the failing line.
2. Read the traceback.
3. Understand the operation being performed.
4. Identify what could go wrong.
5. Check Python documentation when necessary.
6. Select the appropriate exception.
7. Decide how the application should recover.

Official documentation:

https://docs.python.org/3/library/exceptions.html

# 4. Input Validation

Input validation means checking incoming data against application rules before using it.

Example:

```python
marks = 150

if not 0 <= marks <= 100:
    raise ValueError("Marks must be between 0 and 100")
```

Two different types of validation:

**Type 1: Data conversion validation**

```python
marks = float("abc")
```

Python automatically raises `ValueError`.

**Type 2: Business rule validation**

```python
marks = 150

if marks > 100:
    raise ValueError("Marks cannot exceed 100")
```

Our application explicitly raises an exception because the value violates the business rule.

Remember:

- Conversion checks whether data can be interpreted.
- Business validation checks whether data is acceptable to the application.

# 5. try and except

`try` contains code that might raise an exception.

`except` handles a matching exception.

```python
try:
    marks = float(input("Enter marks: "))

except ValueError:
    print("Please enter a valid number")
```

Execution:

- Valid number: conversion succeeds.
- Invalid number: Python raises `ValueError`.
- Matching `except` block executes.

## Handling multiple exceptions

```python
try:
    age = int(input("Enter age: "))
    result = 100 / age

except ValueError:
    print("Enter a valid whole number")

except ZeroDivisionError:
    print("Age cannot be zero")
```

Different exceptions can have different recovery strategies.

# 6. else and finally

## else

The `else` block executes only when the `try` block completes without an exception.

## finally

The `finally` block executes when control leaves the `try` statement, whether an exception occurred or not, subject to abnormal interpreter termination.

Example:

```python
try:
    marks = float(input("Enter marks: "))

except ValueError:
    print("Invalid marks")

else:
    print("Accepted marks:", marks)

finally:
    print("Session ended")
```

Execution:

| Situation | Executed blocks |
|---|---|
| Successful conversion | try → else → finally |
| Conversion failure caught | try → except → finally |

Important:

- `else` means success.
- `finally` means cleanup or final actions.
- `finally` is not a replacement for exception handling.

# 7. Custom Exceptions

Custom exceptions allow developers to create meaningful application-specific errors.

Example:

```python
class InvalidMarksError(ValueError):
    pass
```

Explanation:

- `class` defines a class.
- `InvalidMarksError` is our custom exception.
- `ValueError` is its parent class.
- `pass` means no additional implementation is needed.

Raising it:

```python
raise InvalidMarksError("Marks must be between 0 and 100")
```

Handling it:

```python
try:
    raise InvalidMarksError("Invalid marks")

except InvalidMarksError as error:
    print(error)
```

Useful custom exceptions:

```python
class InvalidMarksError(ValueError):
    pass

class InvalidNameError(ValueError):
    pass

class StudentNotFoundError(Exception):
    pass
```

Benefits:

1. Meaningful error messages.
2. Better error classification.
3. Easier debugging.
4. More precise exception handling.
5. Better application architecture.

# 8. Exception Hierarchy

Python organizes exceptions using inheritance.

Simplified hierarchy:

```text
BaseException
│
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
│
└── Exception
    │
    ├── ValueError
    ├── TypeError
    ├── LookupError
    │   ├── KeyError
    │   └── IndexError
    │
    ├── ArithmeticError
    │   └── ZeroDivisionError
    │
    └── OSError
        ├── FileNotFoundError
        └── PermissionError
```

This is a simplified view; Python has additional exception classes and subclasses.

## Parent and child exceptions

```python
class InvalidMarksError(ValueError):
    pass
```

Because `InvalidMarksError` inherits from `ValueError`, this handler can catch it:

```python
try:
    raise InvalidMarksError("Invalid marks")

except ValueError:
    print("Validation failed")
```

This is called catching a child exception through its parent.

## Exception handling rule

Prefer specific exceptions:

```python
except ValueError:
    print("Invalid value")
```

Avoid casually using:

```python
except:
    print("Something went wrong")
```

Ordinary application code should generally catch `Exception` or a more specific subclass rather than `BaseException`, because `BaseException` also includes important interruption and shutdown exceptions.

# 9. Tracebacks and Debugging

A traceback is a report showing the sequence of function calls that led to an exception.

Example:

```python
def calculate_average(marks):
    total = sum(marks)
    count = len(marks)
    return total / count

def main():
    marks = []
    average = calculate_average(marks)
    print(average)

main()
```

The empty list causes division by zero.

Example traceback:

```text
Traceback (most recent call last):
  File "main.py", line 10, in <module>
    main()
  File "main.py", line 8, in main
    average = calculate_average(marks)
  File "main.py", line 4, in calculate_average
    return total / count
ZeroDivisionError: division by zero
```

## How to read a traceback

1. Read the final line to identify the exception type and message.
2. Find the last file and line entry to locate the failure.
3. Read the earlier entries to understand how execution reached that location.

A traceback provides:

- Exception type.
- Error message.
- File name.
- Line number.
- Function call sequence.
- Failure location.

# 10. Exception Chaining

Exception chaining connects an application-level exception to the original exception that caused it.

Example:

```python
class InvalidMarksError(ValueError):
    pass

try:
    marks = float("abc")

except ValueError as original_error:
    raise InvalidMarksError(
        "Invalid marks entered"
    ) from original_error
```

## Understanding the syntax

```python
except ValueError as original_error:
```

- Catches `ValueError`.
- Stores the caught exception in `original_error`.
- `original_error` is an ordinary variable name, not a Python keyword.

```python
raise InvalidMarksError("Invalid marks") from original_error
```

- Raises a new custom exception.
- Explicitly preserves the original exception as its cause.

The traceback can show:

```text
ValueError: could not convert string to float: 'abc'

The above exception was the direct cause of the following exception:

InvalidMarksError: Invalid marks entered
```

Other chaining syntax:

```python
raise NewError("message") from None
```

This suppresses displaying the original exception context.

## Why exception chaining matters

It helps developers understand:

- What failed at the technical level.
- Why the application raised its own exception.
- How the original failure relates to the new error.

# 11. Defensive Programming

Defensive programming means designing software to handle invalid data, unexpected situations and failures safely.

## Five important principles

### 1. Catch specific exceptions

Prefer:

```python
except ValueError:
    print("Invalid input")
```

Instead of catching everything without a reason.

### 2. Validate data at boundaries

Validate data when it enters the application.

Examples:

- User input.
- API responses.
- File contents.
- Database records.

### 3. Fail early and clearly

Reject invalid data before it creates more problems.

### 4. Keep try blocks small

Only place operations that might fail in the relevant `try` block.

### 5. Don't use exceptions for normal control flow

Use conditions for expected decisions. Use exceptions for exceptional situations.

## Important floating-point edge cases

Python accepts:

```python
float("nan")
float("inf")
float("-inf")
```

These are not ordinary finite numbers.

Use:

```python
import math

math.isfinite(85)                # True
math.isfinite(float("nan"))      # False
math.isfinite(float("inf"))      # False
```

For marks validation, non-finite values should be rejected.

# 12. Exception Propagation

Exception propagation means an exception travels up through function calls until a matching handler is found.

Example:

```python
def calculate():
    return 10 / 0

def process():
    calculate()

def main():
    try:
        process()

    except ZeroDivisionError:
        print("Cannot divide by zero")

main()
```

Execution:

```text
main()
  ↓
process()
  ↓
calculate()
  ↓
ZeroDivisionError
  ↓
Propagates back to process()
  ↓
Propagates back to main()
  ↓
Matching except handles it
```

Important:

A function doesn't always need to catch an exception itself. It can allow the exception to propagate to a higher level that knows how to recover.

# 13. AI Engineering Relevance

Exception handling is especially important in AI applications because external services and model responses can fail.

| AI application problem | Possible handling approach |
|---|---|
| LLM API timeout | Bounded retry or report timeout |
| API rate limit | Respect retry guidance and back off |
| Invalid JSON response | Catch JSON parsing errors |
| Missing API configuration | Report configuration error |
| Network failure | Handle connection errors |
| Unexpected response format | Validate response structure |

Example: malformed JSON handling.

```python
import json

response = '{"name": "Asha", "marks": }'

try:
    data = json.loads(response)

except json.JSONDecodeError as error:
    print("Invalid API response:", error)
```

In a real application, the correct recovery strategy depends on whether the failure is temporary, permanent, or caused by invalid data.

# 14. Day 4 Project — Student Result Validation System

File:

`02-ai-engineering/day-04/validators.py`

## Functions to implement

| Function | Responsibility |
|---|---|
| `parse_marks()` | Convert and validate marks |
| `parse_name()` | Clean and validate student names |
| `safe_average()` | Calculate average safely |
| `get_student()` | Retrieve a student safely |
| `read_int_in_range()` | Accept validated whole-number input |
| `parse_marks_line()` | Parse student records |
| `process_batch()` | Process multiple records and collect errors |

## Example student record

Input:

```text
Asha,80,90,70
```

Expected result:

```python
("Asha", [80.0, 90.0, 70.0])
```

Invalid record:

```text
Ravi,abc,80,90
```

Expected behavior:

- Reject the invalid mark.
- Provide a meaningful error.
- Continue processing other records when using batch processing.

# 15. Testing and Failure-Path Verification

Test both successful and unsuccessful cases.

Example:

```python
def raises(exc_type, func, *args):
    try:
        func(*args)

    except exc_type:
        return True

    return False
```

Tests:

```python
assert parse_marks("85") == 85.0
assert parse_marks("0") == 0.0
assert parse_marks("100") == 100.0

assert raises(InvalidMarksError, parse_marks, "abc")
assert raises(InvalidMarksError, parse_marks, "101")
assert raises(InvalidMarksError, parse_marks, "-1")
assert raises(InvalidMarksError, parse_marks, "nan")
assert raises(InvalidMarksError, parse_marks, "inf")

assert raises(ValueError, safe_average, [])

print("All checks passed")
```

Other important tests:

- Empty student name.
- Name containing digits.
- Missing dictionary key.
- Empty batch.
- All-invalid batch.
- Extra commas in records.
- Non-numeric marks.
- Invalid integer input.

Testing should cover both normal execution and failure paths.

# 16. Important Engineering Trade-offs

| Situation | Suitable strategy |
|---|---|
| Invalid user input | Ask again |
| Invalid batch record | Record error and continue |
| Missing required student | Raise a meaningful exception |
| Empty marks list | Reject average calculation |
| Temporary API timeout | Bounded retry |
| Invalid API response | Reject or handle response safely |
| Critical transaction failure | Stop and report failure |

Important: Retrying indefinitely is dangerous. Use a maximum retry count and appropriate timeout policies.

# 17. Day 4 Key Takeaways

1. Exceptions interrupt normal program execution.
2. Python raises many exceptions automatically.
3. Applications can raise custom exceptions for business rules.
4. `try` and `except` handle failures.
5. `else` executes when no exception occurs.
6. `finally` is useful for cleanup.
7. Tracebacks reveal the path to a failure.
8. Exception inheritance allows parent handlers to catch child exceptions.
9. Exception propagation allows errors to travel to higher-level handlers.
10. Exception chaining preserves the original cause.
11. Defensive programming prevents invalid data from damaging application behavior.
12. AI applications need reliable failure handling for external APIs and model responses.

---

## Day 4 Completion Checklist

- [ ] Understand all exception types and how to identify them.
- [ ] Understand `try`, `except`, `else`, `finally`.
- [ ] Understand custom exceptions.
- [ ] Understand exception hierarchy.
- [ ] Understand tracebacks.
- [ ] Understand exception chaining.
- [ ] Understand exception propagation.
- [ ] Understand defensive programming.
- [ ] Complete all seven validation functions.
- [ ] Test valid and invalid inputs.
- [ ] Document failure cases in README.
- [ ] Push Day 4 work to GitHub.

**Day 4 final outcome:** Build reliable Python programs that validate incoming data, handle expected failures, preserve debugging information and recover safely when appropriate.
