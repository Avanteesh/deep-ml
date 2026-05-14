import numpy as np

def jacobian_matrix(f, x: list[float], h: float = 1e-5) -> list[list[float]]:
	"""
	Compute the Jacobian matrix using numerical differentiation.
	
	Args:
		f: Function that takes a list and returns a list
		x: Point at which to evaluate the Jacobian
		h: Step size for finite differences
	
	Returns:
		Jacobian matrix as list of lists
	"""
	# Your code here
	x = np.array(x, dtype=np.float64)
	#print((np.array(f(x + h)) - np.array(f(x)))/h)
	fx = f(x)
	jacobian = np.zeros((len(fx),len(x)), dtype=np.float64)
	for j in range(len(x)):
		x_copy = np.copy(x)
		x_copy[j] += h
		dx = (np.array(f(x_copy)) - np.array(f(x)))/h
		jacobian[:,j] = dx
	return jacobian