import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    result = []
    if num_classes is None:
        num_classes = max(y) + 1
    for i in y:
        temp = [0] * num_classes
        temp[i] = 1
        result.append(temp)
    return np.array(result)