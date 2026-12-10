import numpy as np

def stratified_split(X: list, y: list,
                     test_size: float = 0.2, seed: int = 42) -> dict:

    rng = np.random.default_rng(seed)

    result_indecies = {}

    for i in range(len(y)):
        if y[i] not in result_indecies:
            result_indecies[y[i]] = []

        result_indecies[y[i]].append(i)

    for key in sorted(result_indecies.keys()):
        rng.shuffle(result_indecies[key])

    final_indecies = {}

    for key in sorted(result_indecies.keys()):

        final_indecies[key] = {}
        final_indecies[key]['train_idx'] = []
        final_indecies[key]['test_idx'] = []

        n = len(result_indecies[key])
        n_test = round(n * test_size)

        if n > 1:
            n_test = min(n_test, n - 1)

        for i in range(n):
            if i < n_test:
                final_indecies[key]['test_idx'].append(
                    result_indecies[key][i]
                )
            else:
                final_indecies[key]['train_idx'].append(
                    result_indecies[key][i]
                )

    train_idx = []
    test_idx = []

    for key in final_indecies.keys():
        train_idx.extend(final_indecies[key]['train_idx'])
        test_idx.extend(final_indecies[key]['test_idx'])

    train_idx.sort()
    test_idx.sort()

    X = np.array(X)
    y = np.array(y)

    result = {}

    result['X_train'] = X[train_idx]
    result['X_test'] = X[test_idx]
    result['y_train'] = y[train_idx]
    result['y_test'] = y[test_idx]

    return result