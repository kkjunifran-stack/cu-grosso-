def calculate_statistics(numbers):
    """
    Calculate basic statistics for a list of numbers.

    Args:
        numbers (list): A list of numeric values.

    Returns:
        tuple: (total, mean, maximum, minimum)
    """
    total = sum(numbers)
    mean = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    return total, mean, maximum, minimum

# Example usage
numbers = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
total, mean, maximum, minimum = calculate_statistics(numbers)
print("Total:", total)
print("Mean:", mean)
print("Maximum:", maximum)
print("Minimum:", minimum)