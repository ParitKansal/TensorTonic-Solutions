import numpy as np

def gradient_check_product_chain(
    a: float,
    b: float,
    c: float,
    f: float,
    h: float,
) -> tuple[float, list, list, float]:
    """
    Returns loss, analytic gradients, numerical gradients, and maximum error.
    """
    a = np.array(a, dtype=np.float64)
    b = np.array(b, dtype=np.float64)
    c = np.array(c, dtype=np.float64)
    f = np.array(f, dtype=np.float64)

    e = a*b+c
    L = e*f

    def fun(a_, b_, c_, f_):
      return np.array((a_*b_+c_)*f_, dtype=np.float64)
    first = L
    second = np.array([b*f, a*f, f, a*b+c], dtype=np.float64)
    third = np.array([(fun(a+h,b,c,f)-fun(a,b,c,f))/h,
                    (fun(a,b+h,c,f)-fun(a,b,c,f))/h,
                    (fun(a,b,c+h,f)-fun(a,b,c,f))/h,
                    (fun(a,b,c,f+h)-fun(a,b,c,f))/h
                    ], dtype=np.float64)
    forth = np.max(np.abs(third-second, dtype=np.float64))
    return tuple([float(first), second.tolist(), third.tolist(), float(forth)])
