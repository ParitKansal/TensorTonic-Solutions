import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """
    def fun(coefficients: list, x: float) -> float:
      result = np.array(0.0, dtype = np.float64)
      for i, coefficient in zip(range(len(coefficients)), coefficients[::-1]):
        result = result*x + coefficient
      return result

    coefficients = np.array(coefficients)
    x = np.array(x, dtype = np.float64)
    h = np.array(h, dtype = np.float64)
    f_x = fun(coefficients, x)
    f_xh = fun(coefficients, x + h)
    return tuple([f_x, f_xh, np.divide(f_xh-f_x, h, dtype = np.float64).tolist()])