import numpy as np

def lasso_regression(X: list, y: list, alpha: float, lr: float, epochs: int) -> tuple:
    """
    Returns the fitted weight list and bias.
    """
    
    X = np.array(X, dtype = np.float64)
    y = np.array([[i] for i in y], dtype = np.float64)
    m = len(X)
    n = len(X[0])
    
    w = np.array([[0.0] for i in range(len(X[0]))], dtype = np.float64)
    b = np.array(0.0, dtype = np.float64)
    for epoch in range(epochs):
      e = np.dot(X, w) + b - y
    
      dw = (2/m)*np.dot(X.T, e) + alpha*np.sign(w)
      db = (2/m)*np.sum(e)
    
      w = w - lr*dw
      b = b - lr*db
    
    return ([x[0] for x in w.tolist()], b)
