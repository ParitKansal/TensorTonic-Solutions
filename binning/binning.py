import numpy as np
def binning(values: list, num_bins: int) -> list:
    """
    Returns the equal-width bin index of every value.
    """
    # Write code here
    min_ = np.min(values)
    max_ = np.max(values)
    w = (max_ - min_) / num_bins
    if w == 0:
        return [0]* len(values)
    result = []
    for x in values:
        result.append(min(int(np.floor((x-min_)/w)), int(num_bins-1)))
    return result