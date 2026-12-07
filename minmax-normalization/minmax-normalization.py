import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    X = np.array(X, dtype=np.float64)
    max_ = np.max(X, axis=axis, keepdims=True)
    min_ = np.min(X, axis=axis, keepdims=True)
    return np.divide(
        np.subtract(X, min_),
        np.subtract(max_, min_),
        out=np.zeros_like(X),
        where=max_ - min_ > eps,
    )
    # Write code here
    pass