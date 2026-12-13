def bubble_sort(numbers):
    """Return a sorted copy of an iterable using bubble sort.

    Args:
        numbers: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    # This function has been refactored.
    result = list(numbers)

    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break

    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of the provided numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.
    """
    # This function has been simplified.
    return sum(number ** 2 for number in numbers)
