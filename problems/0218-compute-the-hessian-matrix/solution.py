import numpy as np
from typing import Callable

def compute_hessian(f: Callable[[list[float]], float], point: list[float], h: float = 1e-5) -> list[list[float]]:
	"""
	Compute the Hessian matrix of function f at the given point using finite differences.
	
	Args:
		f: A scalar function that takes a list of floats and returns a float
		point: The point at which to compute the Hessian (list of coordinates)
		h: Step size for finite differences (default: 1e-5)
		
	Returns:
		The Hessian matrix as a list of lists (n x n where n = len(point))
	"""
	# Your code here
	point = np.array(point)
	hessian_mat = np.zeros((len(point), len(point)))
	for k in range(len(point)):
		for j in range(len(point)):
			p_copy1 = np.copy(point)
			p_copy2 = np.copy(point)
			if k == j:
				p_copy1[j] += h 
				p_copy2[j] -= h
				hessian_mat[k][j] = (np.array(f(p_copy1)) - 2*np.array(f(point)) + np.array(f(p_copy2)))/h**2
			else:
				p_copy1[k] += h 
				p_copy1[j] += h 
				p_copy2[k] += h 
				p_copy2[j] -= h
				p_copy3 = np.copy(point)
				p_copy4 = np.copy(point)
				p_copy3[k] -= h 
				p_copy3[j] += h 
				p_copy4[k] -= h 
				p_copy4[j] -= h
				hessian_mat[k][j] = (np.array(f(p_copy1)) - np.array(f(p_copy2)) - np.array(f(p_copy3)) + np.array(f(p_copy4)))/(4*h**2)	
			
	return hessian_mat