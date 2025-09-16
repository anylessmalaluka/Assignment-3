def calculate_average(*args):
    """
    Calculate the average of a given set of numbers.

    Parameters:
        *args (float or int): A variable number of numeric values.

    Returns:
        float: The average of the input numbers.
               Returns 0 if no arguments are provided.

    Example:
        >>> calculate_average(10, 20, 30)
        20.0
        >>> calculate_average(5)
        5.0
        >>> calculate_average()
        0
    """
    if not args:  # handle case when no numbers are provided
        return 0
    return sum(args) / len(args)