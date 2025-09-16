class NegativeNumberError(Exception):
    """Custom exception for negative numbers."""
    pass


def check_positive(num):
    if num < 0:
        raise NegativeNumberError("Negative numbers are not allowed!")
    return num


try:
    print(check_positive(-5))
except NegativeNumberError as e:
    print("Error:", e)