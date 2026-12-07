import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    std = np.std(X, axis=axis, keepdims=True, dtype=float)
    mean = np.mean(X, axis=axis, keepdims=True, dtype=float)
    
    return np.divide(
        np.subtract(X, mean, dtype=float),
        std,
        out=np.zeros_like(X, dtype=float),
        where=std > eps,
        dtype=float
    )