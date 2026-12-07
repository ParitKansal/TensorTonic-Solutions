def lag_features(series: list, lags: list) -> list:
    """
    Returns the lag feature matrix.
    """
    # Write code here
    max_ = max(lags)
    result = []
    for i in range(max_, len(series)):
        temp = []
        for lag in lags:
            temp.append(series[i-lag])
        result.append(temp)
    return result
    