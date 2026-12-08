import math
import numpy as np

def rolling_std(values: list, window_size: int) -> list:
    """
    Returns the population standard deviation of every complete window.
    """
    # Write code here
    result = []
    for i in range(window_size, len(values)+1):
        result.append(np.std(values[i-window_size:i]))
    return result
