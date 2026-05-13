import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
	"""
	Calculate the magnitude and direction of a gradient vector.
	
	Args:
		gradient: A list representing the gradient vector
	
	Returns:
		Dictionary containing:
		- magnitude: The L2 norm of the gradient
		- direction: Unit vector in direction of steepest ascent
		- descent_direction: Unit vector in direction of steepest descent
	"""
	# Your code here
	gradient = np.array(gradient)
	result = {}
	result["magnitude"] = np.linalg.norm(gradient)
	if result["magnitude"] == 0:
		result["direction"] = [0 for i in range(len(gradient))]
	else:
		result["direction"] = (gradient / result["magnitude"]).tolist()
	result["descent_direction"] = [-1*i for i in result["direction"]]
	return result