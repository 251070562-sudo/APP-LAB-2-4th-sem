def check_positive_number(number):
    assert number is not None, f"{number} cannot be None"
    assert number != 0, f"{number} cannot be zero"

    if number > 0:
        print(f"{number} is a positive number")
    else:
        print(f"{number} is a negative number")