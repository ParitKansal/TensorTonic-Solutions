def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    sum_map = {}
    count_map = {}
    for category, target in zip(categories, targets):
        sum_map[category] = sum_map.get(category, 0) + target
        count_map[category] = count_map.get(category, 0) + 1
    sum_map, count_map
    map = {}
    for category in set(categories):
        map[category] = sum_map[category] / count_map[category]
    reuslt = []
    for category in categories:
        reuslt.append(map[category])
    return reuslt