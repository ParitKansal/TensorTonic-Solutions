import math

def log_transform(values: list) -> list:
    """
    Returns the log1p-transformed values. Rounding to four decimals is optional.
    """
    # Write code here
    X = np.array(values, dtype=np.float64)
    result = np.log(
        np.add(
            np.array(1, dtype=np.float64), X
        )
    )
    return result.tolist()