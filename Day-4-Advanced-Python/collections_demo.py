subjects = ("Python", "DBMS", "Data Structures")  # Tuple (immutable)
raw_marks = [78, 85, 92, 85, 64, 90]              # List (allows duplicates)
unique_marks = set(raw_marks)                     # Set (removes duplicates)

# List comprehension: filter distinction marks (>= 75)
distinction_marks = [m for m in raw_marks if m >= 75]

# Dictionary & Dictionary comprehension
students = [
    {"id": 101, "name": "Onkar", "marks": 88.5},
    {"id": 102, "name": "Rohan", "marks": 76.0},
    {"id": 103, "name": "Sneha", "marks": 93.0},
]
id_to_name = {s["id"]: s["name"] for s in students}

# Lambda with map(), filter(), and sorted()
bonus_marks = list(map(lambda m: m + 2, raw_marks))
top_students = list(filter(lambda s: s["marks"] >= 85, students))
ranked_students = sorted(students, key=lambda s: s["marks"], reverse=True)

print("Subjects Tuple:", subjects)
print("Unique Marks Set:", unique_marks)
print("Distinction Marks:", distinction_marks)
print("ID Mapping Dict:", id_to_name)
print("Top Students:", [s["name"] for s in top_students])
print("Ranked by Marks:", [(s["name"], s["marks"]) for s in ranked_students])
