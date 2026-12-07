def exponential_moving_average(values: list, alpha: float) -> list:
    """
    Returns the exponential moving average at every position.
    """
    # Write code here
    result = [values[0]]
    for x in range(1, len(values)):
      result.append(
          alpha * values[x] + (1-alpha) * result[x - 1]
      )
    return result