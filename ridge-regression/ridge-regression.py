import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    # Write code here
    X = np.array(X)
    y = np.array([[i] for i in y])
    return [i[0] for i in np.dot(np.dot(np.linalg.inv(np.dot(X.T, X)+ lam * np.identity(len(X[0]))), X.T), y)]