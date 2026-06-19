def find_min_max(arr: list) -> tuple:
    """
    Finds minimum and maximum elements in an array using divide and conquer.

    Args:
        arr: List of numbers

    Returns:
        Tuple (min, max)
    """
    if len(arr) == 1:
        return arr[0], arr[0]

    if len(arr) == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))

    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    return min(left_min, right_min), max(left_max, right_max)


if __name__ == "__main__":
    test_cases = [
        [3, 1, 4, 1, 5, 9, 2, 6, 5, 3],
        [42],
        [-5, -1, -10, -3],
        [0, 100, 50, 25, 75],
        list(range(1, 101)),
    ]

    for arr in test_cases:
        result = find_min_max(arr)
        print(f"Array: {arr[:10]}{'...' if len(arr) > 10 else ''}")
        print(f"Min: {result[0]}, Max: {result[1]}\n")
