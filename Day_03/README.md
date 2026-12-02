# Day 3 – Python Collections

**Track:** AI Engineering  
**Language:** Python  
**Topics:** Lists, Tuples, Sets, Dictionaries

## 1. Lists

A list is an ordered and mutable collection.

```python
numbers = [10, 20, 30]
numbers.append(40)
numbers[0] = 15
```

Key points:
- Ordered collection.
- Mutable: elements can be changed.
- Supports indexing and slicing.
- Allows duplicate elements.
- Common methods: `append()`, `extend()`, `insert()`, `remove()`, `pop()`, `sort()`.

## 2. Tuples

A tuple is an ordered and immutable collection.

```python
student = ("Arun", 90, "A")

name, marks, grade = student
```

Key points:
- Ordered collection.
- Immutable: elements cannot be reassigned.
- Supports indexing and slicing.
- Supports tuple unpacking.
- Single-element tuple requires a comma: `(10,)`.

## 3. Sets

A set stores unique elements.

```python
numbers = [1, 2, 2, 3, 3, 4]
unique_numbers = set(numbers)
```

Key points:
- Stores unique elements.
- No guaranteed indexing or order.
- Mutable.
- Useful for removing duplicates.
- Elements must be hashable.

### Set operations

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a | b   # Union
a & b   # Intersection
a - b   # Difference
a ^ b   # Symmetric difference
```

### Important methods

- `add()` – add an element.
- `remove()` – remove an element; raises KeyError if missing.
- `discard()` – remove an element without error if missing.
- `in` – check membership.

**Important:** `{}` creates an empty dictionary. Use `set()` to create an empty set.

## 4. Dictionaries

A dictionary stores key-value pairs.

```python
student = {
    "Name": "Arun",
    "Marks": 80,
    "Grade": "B"
}
```

### Access and update

```python
student["Name"]
student["Marks"] = 95
student["age"] = 21
```

### Important methods

| Method | Purpose |
|---|---|
| `keys()` | Returns keys |
| `values()` | Returns values |
| `items()` | Returns key-value pairs |
| `get()` | Safely accesses a value |
| `update()` | Adds or updates entries |
| `pop()` | Removes an entry |
| `clear()` | Removes all entries |

### Missing keys

```python
student["Email"]              # KeyError if missing
student.get("Email")          # Returns None
student.get("Email", "N/A")   # Returns N/A
```

Important:
- Keys must be unique.
- Values can be duplicated.
- Assigning to an existing key updates its value.
- Dictionaries are mutable.
- Dictionaries preserve insertion order.

### Dictionary iteration

```python
for key, value in student.items():
    print(key, value)
```

## 5. Nested Dictionaries

A nested dictionary contains dictionaries inside another dictionary.

```python
students = {
    "s1": {"name": "Arun", "marks": 90},
    "s2": {"name": "Priya", "marks": 95}
}
```

Access nested values:

```python
students["s2"]["name"]
students["s1"]["marks"]
```

Update nested values:

```python
students["s1"]["marks"] = 100
```

Iterate:

```python
for student_id, details in students.items():
    print(details["name"], details["marks"])
```

## 6. Word Frequency Counter

A dictionary can count how often each word occurs.

```python
text = "AI is powerful and AI is useful"

words = text.split()
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
```

Shorter alternative:

```python
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
```

### Execution logic

1. Split the sentence into words.
2. Create an empty dictionary.
3. Check whether the word already exists.
4. If it exists, increment its count.
5. Otherwise, create it with count 1.

## 7. Common Mistakes

1. `{}` creates an empty dictionary, not a set.
2. Sets do not support indexing.
3. `remove()` and `discard()` behave differently.
4. `a - b` and `b - a` can give different results.
5. `^` is symmetric difference, not union.
6. Missing dictionary keys can raise KeyError.
7. Duplicate dictionary keys are not allowed.
8. `.items()` returns key-value pairs.
9. Nested dictionary access requires accessing each level.
10. Avoid naming variables `list`, `set`, or `dict` because these are Python built-ins.

## 8. Day 3 Learning Checklist

- [ ] Understand lists and their operations.
- [ ] Understand tuple immutability and unpacking.
- [ ] Understand sets and uniqueness.
- [ ] Practise set mathematical operations.
- [ ] Understand dictionary key-value pairs.
- [ ] Practise dictionary methods.
- [ ] Understand nested dictionaries.
- [ ] Build a word frequency counter.
- [ ] Complete 10 comprehensive practice questions.

## 9. Key Learning Principle

Choose the right collection based on the problem:

- List: ordered, changeable sequence.
- Tuple: ordered, fixed sequence.
- Set: unique elements.
- Dictionary: key-value data.

**Goal:** Understand the logic, write programs independently, and apply Python collections in real-world AI Engineering projects.
