def frequency_encoding(values: list) -> list:
    """
    Returns the relative frequency of every input value.
    """
    # Write code here
    count = {}
    for x in values:
        if x in count:
            count[x] += 1
        else:
            count[x] = 1
    result = []
    for x in values:
        result.append(count[x] / len(values))
    return result