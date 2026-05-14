import numpy as np


def train_neuron(features: np.ndarray, labels: np.ndarray, initial_weights: np.ndarray, initial_bias: float, learning_rate: float, epochs: int) -> tuple[np.ndarray, float, list[float]]:
    N = labels.shape[0]
    updated_weights = np.copy(initial_weights)
    updated_bias = initial_bias
    mse_values = []
    
    for _ in range(epochs):
        # 1. Compute linear combination using dot product: shape (N,)
        z = np.dot(features, updated_weights) + updated_bias
        
        # 2. Compute sigmoid activation: shape (N,)
        sig_z = 1 / (1 + np.exp(-z))
        
        # 3. Calculate and record MSE loss before the update
        loss = np.sum((sig_z - labels) ** 2) / N
        mse_values.append(round(float(loss), 4))
        
        # 4. Compute the common derivative chain rule factor: shape (N,)
        # dL/da = 2*(sig_z - labels)/N, da/dz = sig_z*(1 - sig_z)
        dz = (2 / N) * (sig_z - labels) * sig_z * (1 - sig_z)
        
        # 5. Compute gradients using matrix operations
        dloss_dwi = np.dot(features.T, dz)  # shape matches updated_weights
        dloss_db = np.sum(dz)                # scalar
        
        # 6. Update parameters
        updated_weights -= learning_rate * dloss_dwi
        updated_bias -= learning_rate * dloss_db
        
    # Round final outputs to 4 decimal places
    return np.round(updated_weights, 4), round(float(updated_bias), 4), mse_values
