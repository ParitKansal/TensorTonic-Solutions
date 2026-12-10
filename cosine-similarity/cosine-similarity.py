import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a = np.array(a, dtype=np.float64)
    b = np.array(b, dtype=np.float64)
    dot = np.dot(a, b)
    if dot == np.array(0.0):
      return float(0.0)
    return float(dot/(np.sqrt(np.dot(a, a))*np.sqrt(np.dot(b, b))))
    