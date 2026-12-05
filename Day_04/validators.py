# AI Engineering Day 4 — validators.py

```python
import math


# ==============================
# 1. CUSTOM EXCEPTIONS
# ==============================

class InvalidMarksError(ValueError):
    """Raised when marks are invalid."""


class InvalidNameError(ValueError):
    """Raised when a student name is invalid."""


class StudentNotFoundError(Exception):
    """Raised when a student does not exist."""


class InvalidRecordError(ValueError):
    """Raised when a student record is invalid."""


# ==============================
# 2. MARKS VALIDATION
# ==============================

def parse_marks(text, low=0, high=100):
    try:
        value = float(text)

    except (ValueError, TypeError) as original_error:
        raise InvalidMarksError(
            f"Invalid marks input: {text}"
        ) from original_error

    if not math.isfinite(value):
        raise InvalidMarksError("Marks must be a finite number")

    if not low <= value <= high:
        raise InvalidMarksError(
            f"Marks must be between {low} and {high}"
        )

    return value


# ==============================
# 3. NAME VALIDATION
# ==============================

def parse_name(text):
    if not isinstance(text, str):
        raise InvalidNameError("Name must be text")

    name = text.strip()

    if not name:
        raise InvalidNameError("Name cannot be empty")

    if any(char.isdigit() for char in name):
        raise InvalidNameError("Name cannot contain digits")

    return name


# ==============================
# 4. SAFE AVERAGE
# ==============================

def safe_average(marks_list):
    if not marks_list:
        raise ValueError("Cannot calculate average of empty marks")

    return sum(marks_list) / len(marks_list)


# ==============================
# 5. STUDENT LOOKUP
# ==============================

def get_student(students, name):
    try:
        return students[name]

    except KeyError as original_error:
        raise StudentNotFoundError(
            f"Student '{name}' not found"
        ) from original_error


# ==============================
# 6. INTEGER INPUT VALIDATION
# ==============================

def read_int_in_range(prompt, low, high):
    while True:
        text = input(prompt)

        try:
            value = int(text)

        except ValueError:
            print("Please enter a valid whole number")
            continue

        if not low <= value <= high:
            print(f"Enter a number between {low} and {high}")
            continue

        return value


# ==============================
# 7. STUDENT RECORD PARSING
# ==============================

def parse_marks_line(line):
    fields = line.split(",")

    if len(fields) < 2:
        raise InvalidRecordError(
            "Record must contain a name and at least one mark"
        )

    if len(fields) > 4:
        raise InvalidRecordError(
            "Record contains too many fields"
        )

    name = parse_name(fields[0])

    marks = []

    for item in fields[1:]:
        try:
            marks.append(parse_marks(item))

        except InvalidMarksError as original_error:
            raise InvalidRecordError(
                f"Invalid mark '{item}' in student record"
            ) from original_error

    return name, marks


# ==============================
# 8. BATCH PROCESSING
# ==============================

def process_batch(lines):
    good_records = []
    errors = []

    for line_number, line in enumerate(lines, start=1):
        try:
            record = parse_marks_line(line)
            good_records.append(record)

        except InvalidRecordError as error:
            errors.append({
                "line": line_number,
                "error": str(error)
            })

    return good_records, errors


# ==============================
# 9. BASIC TESTING
# ==============================

if __name__ == "__main__":

    print("MARKS TEST")
    print(parse_marks("85"))

    print("\nNAME TEST")
    print(parse_name("  Asha  "))

    print("\nAVERAGE TEST")
    print(safe_average([80, 90, 70]))

    print("\nSTUDENT LOOKUP TEST")
    students = {
        "Asha": [80, 90, 70],
        "Ravi": [75, 85, 95]
    }

    print(get_student(students, "Asha"))

    print("\nRECORD PARSING TEST")
    print(parse_marks_line("Asha,80,90,70"))

    print("\nBATCH PROCESSING TEST")
    records = [
        "Asha,80,90,70",
        "Ravi,75,85,95",
        "Kumar,abc,80,90",
        "Meena,85,90,95"
    ]

    good_records, errors = process_batch(records)

    print("Valid records:", good_records)
    print("Errors:", errors)
```
