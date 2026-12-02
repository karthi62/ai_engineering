# DAY 3 - PYTHON COLLECTIONS

# 1. LISTS
numbers = [10, 20, 30]
numbers.append(40)
numbers[0] = 15

print("LIST:", numbers)


# 2. TUPLES
student_record = ("Arun", 90, "A")

name, marks, grade = student_record

print("\nTUPLE")
print(name, marks, grade)


# 3. SETS
numbers = [1, 2, 2, 3, 3, 4]
unique_numbers = set(numbers)

print("\nSETS")
print("Unique numbers:", unique_numbers)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)
print("Symmetric Difference:", a ^ b)


# 4. DICTIONARIES
student = {
    "Name": "Arun",
    "Marks": 80,
    "Grade": "B"
}

student["Marks"] = 95
student["age"] = 21

print("\nDICTIONARY")

for key, value in student.items():
    print(key, value)

print(student.get("Email", "Email not available"))


# 5. NESTED DICTIONARIES
students = {
    "s1": {"name": "Arun", "marks": 90},
    "s2": {"name": "Priya", "marks": 95},
    "s3": {"name": "Karthik", "marks": 85}
}

print("\nNESTED DICTIONARY")

print("Priya's marks:", students["s2"]["marks"])

students["s1"]["marks"] = 100

total_marks = 0

for student_id, details in students.items():
    total_marks += details["marks"]

print("Total Marks:", total_marks)
print("Average Marks:", total_marks / len(students))


# 6. WORD FREQUENCY COUNTER
text = "AI is powerful and AI is useful"

words = text.split()
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("\nWORD FREQUENCY")

for word, count in word_count.items():
    print(word, ":", count)

#another way to count the frequency of words using get() method

for word in words:
    word_count[word] = word_count.get(word,0) +1
print("Word Frequency Count:")
for word,count in word_count.items():
    print(word, ":", count)
