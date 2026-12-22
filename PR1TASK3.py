student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

assert "name" in student and student["name"] == "Rahul", "Key-value pair not found"

print("Student name:", student["name"])
print("Age:", student["age"])