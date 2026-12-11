import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    y = np.array(y, dtype=np.float64)
    map = {}
    for i in y:
      if i not in map:
        map[i] = 0
      map[i] += 1
    
    result = 0.0
    for key in sorted(map.keys()):
      print(key, map[key])
      p = map[key]/len(y)
      result -= p* np.log2(p)
    
    
    return result