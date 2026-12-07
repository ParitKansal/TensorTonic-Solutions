def rank_transform(values: list) -> list:
    """
    Returns the one-based average rank of every value.
    """
    # Write code here
    values_ = sorted(values.copy())
    indices = range(1, len(values)+1)
    map = {}
    for x, y in zip(values_, indices):
      print(x, y)
      if x not in map:
        map[x] = {'sum': 0, 'count': 0, 'avg': 0}
      map[x]['sum'] = map[x]['sum'] + y
      map[x]['count'] = map[x]['count'] + 1
      map[x]['avg'] = map[x]['sum'] / map[x]['count']
    return [map[x]['avg'] for x in values]