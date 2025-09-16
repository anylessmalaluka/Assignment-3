
def classify_number(num: int) -> str:
    """
    Classify a number as Positive, Negative, or Zero.
    :param num: integer input
    :return: classification string
    """
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"


while True:
    try:
        number = int(input("Enter an integer: "))
        print("Result:", classify_number(number))
        break
    except ValueError:
        print("Invalid input! Please enter a valid integer.")

