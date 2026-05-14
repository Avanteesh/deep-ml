import numpy as np
def softmax_derivative(x: list[float]) -> list[list[float]]:
	"""
	Compute the Jacobian matrix of the softmax function.
	
	Args:
		x: Input vector of real numbers
		
	Returns:
		Jacobian matrix J where J[i][j] = d(softmax_i)/d(x_j)
	"""
	# Your code here
	x = np.array(x)
	s_val = np.exp(x)/np.sum(np.exp(x)) # softmax value
	jacobian = np.zeros((x.shape[0], x.shape[0]))
	for k in range(x.shape[0]):
		for j in range(x.shape[0]):
			if k == j:
				jacobian[k][j] = s_val[k] * (1 - s_val[j])
			else:
				jacobian[k][j] = -s_val[k] * s_val[j]
	return jacobian