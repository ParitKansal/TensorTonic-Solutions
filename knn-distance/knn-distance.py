import numpy as np

def knn_distance(X_train: list, X_test: list, k: int) -> np.ndarray:
    """
    Returns a NumPy array with shape (n_test, k).
    """
    # Write code here
    if len(X_test) == 0:
        return np.array([], dtype=int).reshape(0, k)
    X_train = np.array(X_train)
    X_test = np.array(X_test)
    dis_matrix = np.zeros((len(X_test), len(X_train)))
    for i in range(len(X_test)):
      for j in range(len(X_train)):
        dis = X_test[i] - X_train[j]
        dis = np.dot(dis, dis)
        dis = np.sqrt(dis)
        dis_matrix[i][j] = dis
    
    
    result = [[-1]*k for i in range(len(X_test))]
    
    for i in range(len(X_test)):
        temp = np.argsort(dis_matrix[i])
        if len(temp) >= k:
          for j in range(k):
            result[i][j] = temp[j]
        if len(temp) < k:
          for j in range(len(temp)):
            result[i][j] = temp[j] 
    return np.array(result)