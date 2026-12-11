import numpy as np
def k_means_assignment(points: list, centroids: list) -> list:
    """
    Returns the nearest-centroid index for every point.
    """
    # Write code here
    points = np.array(points)
    centroids = np.array(centroids)
    
    distance = []
    for point in points:
      temp = []
      for centroid in centroids:
        diff = centroid-point
        dot = np.dot(diff, diff)
        dis = np.sqrt(dot)
        temp.append(dis)
      distance.append(temp)
    
    result = []
    
    for x in distance:
      result.append(x.index(min(x)))

    return result