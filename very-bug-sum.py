
def very_big_sum(ar):
    """
    Calculate the sum of a list of integers.

    Parameters:
    ar (list): A list of integers.

    Returns:
    int: The sum of the integers in the list.
    """
    # sum(ar)
    result = 0
    i = iter(ar)
    while True:
        try:
            result += next(i)
        except StopIteration:
            break
    return result


if __name__ == '__main__':
    # Example usage
    ar = [1000000001, 1000000002, 1000000003, 1000000004, 1000000005]
    print(very_big_sum(ar))  # Output: 5000000015
