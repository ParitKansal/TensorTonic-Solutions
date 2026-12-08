import numpy as np

def recalibrate_after_downsampling(p: list, negative_keep_rate: float) -> np.ndarray:
    """
    Returns the corrected probabilities for a model trained after keeping only a fraction of the negatives.
    """
    p = np.array(p, dtype=np.float32)
    negative_keep_rate = np.array(negative_keep_rate, dtype=np.float32)
    out = np.copy(p)
    return np.divide(p, np.add(p, np.divide(np.subtract(1, p), negative_keep_rate)), out = out, where=(p != 0) & (p != 1.0))