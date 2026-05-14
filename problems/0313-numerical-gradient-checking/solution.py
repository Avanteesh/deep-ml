import numpy as np

def numerical_gradient_check(f, x, analytical_grad, epsilon=1e-7):
    """
    Perform numerical gradient checking using centered finite differences.
    
    Args:
        f: A function that takes a numpy array and returns a scalar
        x: numpy array, the point at which to check gradient
        analytical_grad: numpy array, the analytically computed gradient
        epsilon: float, small value for finite difference approximation
    
    Returns:
        tuple: (numerical_grad, relative_error)
    """
    # Your code here
    x = np.array(x)
    analytical_grad = np.array(analytical_grad)
    dfdx = np.zeros(x.shape)
    for i in range(len(x)):
        dx = np.copy(x)
        dx2 = np.copy(x)
        dx[i] += epsilon
        dx2[i] -= epsilon
        dfdx[i] = (np.array(f(dx)) - np.array(f(dx2)))/(2*epsilon)  
    relative_error = np.linalg.norm(dfdx - analytical_grad)/(np.linalg.norm(dfdx) + np.linalg.norm(analytical_grad))
    return dfdx, relative_error