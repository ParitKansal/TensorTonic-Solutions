import numpy as np

def time_based_split(timestamps: list, train_end: int, gap: int, val_end: int) -> dict:
    """
    Returns a dictionary with train_idx and val_idx as sorted integer NumPy arrays.
    """
    results = {"train_idx":[], "val_idx": []}
    for i in range(len(timestamps)):
      if timestamps[i] < train_end:
        results["train_idx"].append(i)
      if timestamps[i] >= train_end + gap and timestamps[i] < val_end:
        results["val_idx"].append(i)
    return results
    