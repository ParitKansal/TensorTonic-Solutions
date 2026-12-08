import numpy as np
def winsorize(values: list, lower_pct: float, upper_pct: float) -> list:
    """
    Returns values clipped to the interpolated percentile bounds.
    """
    # Write code here
    
    lower_ = np.percentile(values, lower_pct)
    upper_ = np.percentile(values, upper_pct)
    print(values)
    print(lower_, upper_)
    
    return np.clip(values, lower_, upper_).tolist()