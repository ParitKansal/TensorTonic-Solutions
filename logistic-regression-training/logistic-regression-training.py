import numpy as np

def _sigmoid(z: np.ndarray) -> np.ndarray:
    """
    Returns elementwise sigmoid values.
    """
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def train_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, steps: int = 1000) -> tuple[np.ndarray, float]:
    """
    Returns the trained weights and bias as (w, b).
    """
    # Write code here
    X = np.array(X)
    y = np.array([[i] for i in y])
    w = np.array([[0.0]for _ in range(len(X[0]))])
    b = np.array(0.0)
    m = len(X)

    for step in range(steps):
      y_cap = _sigmoid(np.dot(X, w) + b)
      e = y_cap - y
      dw = (1/m)*np.dot(X.T,e)
      db = (1/m)*np.sum(e)

      w = w - lr*dw
      b = b - lr*db

    
    return ([i[0] for i in w], b)