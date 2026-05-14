import numpy as np
from math import factorial

def taylor_approximation(func_name: str, x: float, n_terms: int) -> float:
    """
    Compute Taylor series approximation for common functions.
    
    Args:
        func_name: Name of function ('exp', 'sin', 'cos')
        x: Point at which to evaluate
        n_terms: Number of terms in the series
    
    Returns:
        Taylor series approximation rounded to 6 decimal places
    """
    match func_name:
        case "exp":
            res = 0
            for k in range(n_terms):
                res += x**k/factorial(k)
            return res 
        case "sin":
            res = x 
            for k in range(1,n_terms):
                res += (((-1)**k) * x**(2*k + 1))/factorial(2*k + 1)
            return res 
        case "cos":
            res = 0
            for k in range(n_terms):
                res += (((-1)**k)*(x**(2*k)))/factorial(2*k)
            return res 
