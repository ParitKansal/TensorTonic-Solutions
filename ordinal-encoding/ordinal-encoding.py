def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    text_to_int = {}
    for x, y in zip(
        ordering, range(len(ordering))
    ):
        text_to_int[x] = y
    
    result = []
    for x in values:
        result.append(text_to_int[x])
    return result