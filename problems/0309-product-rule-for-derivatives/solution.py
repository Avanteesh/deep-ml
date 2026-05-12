import numpy as np

def polyonmial_derivative(f_x):
    df_x = []
    for k in range(1,len(f_x)):
        df_x.append(float(k*f_x[k]))
    return df_x

def polynomial_prod(f_coeffs: list, g_coeffs: list):
    prod = np.zeros(len(f_coeffs)*len(g_coeffs))
    for i in range(len(f_coeffs)):
        for k in range(len(g_coeffs)):
            if prod[i + k] != 0:
                prod[i + k] += f_coeffs[i]*g_coeffs[k]
            else:
                prod[i + k] = f_coeffs[i]*g_coeffs[k]
    if prod[-1] == 0:
        step = 0
        for k in range(len(prod)-1, 0, -1):
            if prod[k] != 0:
                step = k
                break
        prod = prod[:step+1]
    return prod


def product_rule_derivative(f_coeffs: list, g_coeffs: list) -> list:
    if len(f_coeffs) <= 1 and len(g_coeffs) <= 1:
        return 0
    """
    Compute the derivative of the product of two polynomials.
    
    Args:
        f_coeffs: Coefficients of polynomial f, where f_coeffs[i] is the coefficient of x^i
        g_coeffs: Coefficients of polynomial g, where g_coeffs[i] is the coefficient of x^i
    
    Returns:
        Coefficients of (f*g)' as a list of floats rounded to 4 decimal places
    """
    prod = polynomial_prod(f_coeffs, g_coeffs)
    return polyonmial_derivative(prod)

    