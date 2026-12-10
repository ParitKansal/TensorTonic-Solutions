import numpy as np

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    """
    Returns a list of dictionaries with train_idx and val_idx.
    """
    # Write code here
    indices = np.array(range(0, N))
    if shuffle == True:
      indices = np.random.default_rng(seed).permutation(indices)
    temp = N%k
    count = N//k
    result = []
    if temp == 0:
      for i in range(k):
        result.append(
            indices[0: count]
        )
        indices = indices[count:]
    else:
      result = []
      for i in range(temp):
        result.append(
            indices[0: count+1]
        )
        indices = indices[count+1:]
      for i in range(k-temp):
        result.append(
            indices[0: count]
        )
        indices = indices[count:]
    final = []
    for i in range(len(result)):
      a = {"val_idx": result[i], "train_idx":[]}
      for j in range(len(result)):
        if j!=i:

          a['train_idx'] = list(a['train_idx'])+list(result[j])
      a['train_idx'] = np.array(a['train_idx'] )
      final.append(a)

    return final
    pass