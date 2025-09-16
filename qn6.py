def divide_numbers(numerator, denominator):
    try:
        return numerator / denominator
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except TypeError:
        print("Error: Invalid input type. Please use numbers.")


print("Result:", divide_numbers(5, 2))
print("Result:", divide_numbers(5, 0))
print("Result:", divide_numbers(5, "a"))