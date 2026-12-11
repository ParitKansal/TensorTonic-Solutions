import numpy as np

def softmax(z):
    z_max = np.array([[a] for a in np.max(z, axis = 1)])
    z = z - z_max
    exp_z = np.exp(z)
    sum_exp_z = np.array([[a] for a in np.sum(exp_z, axis=1)])
    return exp_z / sum_exp_z
    
def one_hot_encoding(y, num_classes):
  no_of_y = num_classes
  labels = list(set(set(y)))
  label_map = {}
  for i, label in zip(range(num_classes), labels):
    label_map[label] = i
  print(label_map)
  map = {}
  for i in y:
    label = label_map[i]
    temp = [0]*no_of_y
    temp[label] = 1
    map[label] = temp
  y = np.array([map[label_map[i]] for i in y])
  return y

def softmax_regression(X: list, y: list, num_classes: int, lr: float, n_iters: int) -> tuple:
    """
    Returns the fitted weight matrix and bias vector.
    """
    X = np.array(X)
    Y = one_hot_encoding(y, num_classes)
    m = len(X)
    n = len(X[0])
    k = len(Y[0])
    
    
    W = np.zeros((n, k))
    B = np.zeros((1, k))
    
    
    for epoch in range(n_iters):
      y_cap = softmax(np.dot(X, W) + B)
      e = y_cap - Y
    
      dw = (1/m)*np.dot(X.T, e)
      db = (1/m)*np.array([np.sum(e, axis = 0)])
    
      W = W - lr*dw
      B = B - lr*db
    
    return (W, B[0])
