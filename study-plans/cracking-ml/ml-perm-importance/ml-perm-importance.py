import numpy as np

def permutation_importance(X: list, y: list, predict_fn, n_repeats: int = 5, seed: int = 42) -> list:
    """
    Returns one permutation importance per feature.
    """
    X = np.array(X, dtype=np.float64)
    rng = np.random.RandomState(seed)
    
    y_predction = predict_fn(X)
    accuracy = np.mean(y_predction==y)
    print(accuracy)
    importance = []
    for j in range(len(X[0])):
        temp = 0.0
        for r in range(n_repeats):
            X_temp = X.copy()
            X_temp[:, j] = rng.permutation(X_temp[:, j])
            y_predction_temp = predict_fn(X_temp)
            accuracy_temp = np.mean(y_predction_temp==y)
            temp += (accuracy -accuracy_temp)
        temp = temp/n_repeats
        importance.append(temp)
    return importance