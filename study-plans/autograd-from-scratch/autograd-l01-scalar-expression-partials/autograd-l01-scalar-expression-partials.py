def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    a = np.array(a, dtype = np.float64)
    b = np.array(b, dtype = np.float64)
    c = np.array(c, dtype = np.float64)

    return tuple([(a*b+c).tolist(), 
            np.divide((a+h)*b+c - a*b-c, h).tolist(),
            np.divide(a*(b+h)+c - a*b-c, h).tolist(),
            np.divide(a*b+(c+h) - a*b-c, h).tolist()
            ])