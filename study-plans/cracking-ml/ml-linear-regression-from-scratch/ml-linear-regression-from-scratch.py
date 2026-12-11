import numpy as np

def linear_regression_from_scratch(X: list, y: list, lr: float, epochs: int) -> tuple:
    """
    Returns the fitted weight list and bias.
    """
    X = np.array(X, dtype=np.float64)
    y = np.array(y, dtype=np.float64)
    w = np.array(len(X[0])*[0.0], dtype=np.float64)
    b = np.array(0.0, dtype=np.float64)
    for x in range(epochs):
      e = np.dot(X, w)+ b - y
      w = w - lr*(2/len(X))*np.dot(X.T, e)
      b = b - lr*(2/len(X))*np.sum(e)
    return (w, b)