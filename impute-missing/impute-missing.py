def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
  """
  Returns a NumPy array with the same shape as X.
  """
  # Write code here
  dim = 1
  if type(X[0]) == type([]):
    dim = 2
  
  if dim == 1:
    not_na = [x for x in X if (x is not None) and (x != "nan") and (np.isnan(x) == False)]
    if strategy == "mean":
      mean = 0.0
      if len(not_na) != 0:
        mean = np.mean(not_na)
      return np.array([x if (x is not None) and (x != "nan") and (np.isnan(x) == False) else mean for x in X])
    else:
      median = 0.0
      if len(not_na) != 0:
        median = np.median(not_na)
      return np.array([x if (x is not None) and (x != "nan") and (np.isnan(x) == False) else median for x in X])
  
  if dim == 2:
    not_na = []
    for i in range(len(X[0])):
      not_na.append([x[i] for x in X if (x[i] is not None) and (x[i] != "nan") and (np.isnan(x[i]) != True)])
    if strategy == "mean":
      mean = [0.0]*len(X[0])
      for i in range(len(X[0])):
        if len(not_na[i]) != 0:
          mean[i] = np.mean(not_na[i])
      result = []
      for row in X:
        temp = row.copy()
        for i, x in enumerate(row):
          if (x is None) or (x == "nan") or (np.isnan(x) == True):
            temp[i] = mean[i]
        result.append(temp)
      return np.array(result)
    else:
      median = [0.0]*len(X[0])
      for i in range(len(X[0])):
        if len(not_na[i]) != 0:
          median[i] = np.median(not_na[i])
      result = []
      for row in X:
        temp = row.copy()
        for i, x in enumerate(row):
          if (x is None) or (x == "nan") or (np.isnan(x) == True):
            temp[i] = median[i]
        result.append(temp)
      return np.array(result)