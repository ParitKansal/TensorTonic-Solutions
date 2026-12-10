import numpy as np

def majority_classifier(y_train: list, X_test: list) -> np.ndarray:
    """
    Returns a one-dimensional NumPy array.
    """
    # Write code here
    map = {}
    location = {}
    max_ = 0
    mode = []
    for i, x in enumerate(y_train):
      if x not in map and x not in location:
        map[x] = 0
        location[x] = i
      if x not in map:
        map[x] = 0
      map[x] += 1
      if map[x] > max_:
        max_ = map[x]
        mode = [x]
      elif map[x] == max_:
        mode.append(x)

    print(map, location)
    
    if len(mode) == 1:
      return np.array([mode[0]]*len(X_test))
    
    lowest_location = len(X_test)
    for m in mode:
      if location[m] < lowest_location:
        lowest_location = location[m]
        lowest_location_mode = m
    
    return np.array([lowest_location_mode]*len(X_test))
