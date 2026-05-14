import numpy as np

def activation_derivatives(x: float) -> dict[str, float]:
	"""
	Compute the derivatives of Sigmoid, Tanh, and ReLU at a given point x.
	
	Args:
		x: Input value
		
	Returns:
		Dictionary with keys 'sigmoid', 'tanh', 'relu' and their derivative values
	"""
	# Your code here
	result = {}
	result["sigmoid"] = np.exp(-x)/(1 + np.exp(-x))**2
	result["tanh"] = 1 - np.tanh(x)**2
	if x <= 0:
		result["relu"] = 0
	else:
		result["relu"] = 1
	return result