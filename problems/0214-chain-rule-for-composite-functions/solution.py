import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
	"""
	Compute derivative of composite functions using chain rule.
	
	Args:
		functions: List of function names (applied right to left)
		          Available: 'square', 'sin', 'exp', 'log'
		x: Point at which to evaluate derivative
	
	Returns:
		Derivative value at x
	
	Example:
		['sin', 'square'] represents sin(x²)
		['exp', 'sin', 'square'] represents exp(sin(x²))
	"""
	# Your code here
	result = 1
	state = None
	for function in functions[::-1]:
		if function == "square":
			if state == None:
				state = x**2
				result *= 2*x
			else:
				result *= 2*state
				state = state**2
		elif function == "sin":
			if state == None:
				state = np.sin(x)
				result *= np.cos(x)
			else:
				result *= np.cos(state)
				state = np.sin(state)
		elif function == "exp":
			if state == None:
				state = np.exp(x)
				result *= np.exp(x)
			else:
				result *= np.exp(state)
				state = np.exp(state)
		elif function == "log":
			if state == None:
				state = np.log(x)
				result *= 1/x
			else:
				result *= 1/state
				state = np.log(state)
	return result