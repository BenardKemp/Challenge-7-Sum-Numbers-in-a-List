def sum_numbers(numbers: list) -> int | float:
    if not isinstance(numbers, list):
        raise TypeError("Input must be a list")

    total = 0

    for n in numbers:
        if not isinstance(n, (int, float)):
            raise TypeError("All items must be numbers")
        total += n

    return total


print(sum_numbers([10, 2, 3]))
