students = [
    {"name": "Rahul", "age": 20, "course": "Python"},
    {"name": "Priya", "age": 21, "course": "Java"},
    {"name": "Amit", "age": 19, "course": "C++"}
]

keys = set(students[0].keys())

for student in students:
    assert set(student.keys()) == keys, "Dictionary keys are not consistent"

print("All dictionaries have consistent keys")