def robust_scaling(values: list) -> list:
    """
    Returns values centered by the median and scaled by the interquartile range.
    """
    # Write code here
    sorted_values = sorted(values)
    Q2 = np.median(sorted_values)
    if len(sorted_values) % 4 == 0:
        mid = len(sorted_values) // 2
        Q1 = np.median(sorted_values[:mid])
        Q3 = np.median(sorted_values[mid:])
        print(sorted_values[:mid], sorted_values[mid:])
    elif len(sorted_values) % 4 == 1:
        mid = len(sorted_values) // 2
        Q1 = np.median(sorted_values[:mid])
        Q3 = np.median(sorted_values[mid + 1:])
        print(sorted_values[:mid], sorted_values[mid + 1:])
    elif len(sorted_values) % 4 == 2:
        mid = len(sorted_values) // 2
        Q1 = np.median(sorted_values[:mid])
        Q3 = np.median(sorted_values[mid:])
        print(sorted_values[:mid], sorted_values[mid:])
    else:
        mid = len(sorted_values) // 2
        Q1 = np.median(sorted_values[:mid])
        Q3 = np.median(sorted_values[mid + 1:])
        print(sorted_values[:mid], sorted_values[mid + 1:])

    if len(values) == 1:
        return [0] * len(values)
    if Q3 == Q1:
        return [0] * len(values)
    a = np.subtract(values, Q2)
    b = np.subtract(Q3, Q1)
    return np.divide(a, b)