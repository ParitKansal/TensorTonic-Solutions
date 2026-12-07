def polynomial_features(values: list, degree: int) -> list:
    """
    Returns powers from zero through degree for every value.
    """
    # Write code here
    result = []
    for x in values:
      result.append(
          [x**i for i in range(degree+1)]
      )
    return result