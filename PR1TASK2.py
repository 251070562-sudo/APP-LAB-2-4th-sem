string = "Python123"

assert all(char.isalpha() or char.isdigit() for char in string), "String must contain only alphanumeric characters"

print("String is valid")