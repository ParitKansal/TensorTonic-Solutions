import numpy as np

def linear_regression_closed_form(X: list, y: list) -> list:
    """
    Returns the optimal weight vector as a list.
    """
    # Write code here
    X = np.array(X)
    y = np.array([[i] for i in y])
    return [i[0] for i in np.dot(np.dot(np.linalg.inv(np.dot(X.T, X)), X.T), y)]