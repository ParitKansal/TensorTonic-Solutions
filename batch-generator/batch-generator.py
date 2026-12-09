import numpy as np


def batch_generator(X: list, y: list, batch_size: int, seed: int = 42, drop_last: bool = False):
    """
    Returns a generator of (X_batch, y_batch) tuples.
    """
    # Write code here
    X = np.array(X, dtype=np.float64)
    y = np.array(y, dtype=np.float64)

    indices = np.array(range(len(X)))
    rng = np.random.default_rng(seed)
    rng.shuffle(indices)
    no_of_batches = len(X) // batch_size
    for i in range(no_of_batches):
      selected_indices = indices[i*batch_size:i*batch_size+batch_size].copy()
      X_ = []
      y_ = []
      for id in selected_indices:
        X_.append(X[id])
        y_.append(y[id])
      yield (np.array(X_), np.array(y_))
    if drop_last == False and no_of_batches*batch_size != len(X):
      selected_indices = indices[no_of_batches*batch_size:].copy()
      X_ = []
      y_ = []
      for id in selected_indices:
        X_.append(X[id])
        y_.append(y[id])
      yield (np.array(X_), np.array(y_))
