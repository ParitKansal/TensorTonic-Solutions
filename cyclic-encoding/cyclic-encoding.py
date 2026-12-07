import math

def cyclic_encoding(values: list, period: float) -> list:
    """
    Returns the sine and cosine encoding of every cyclic value.
    """
    # Write code here
    result = []
    for x in values:
      result.append(
          [math.sin(2*x*math.pi / period),
           math.cos(2*x*math.pi / period),
          ])
    return result