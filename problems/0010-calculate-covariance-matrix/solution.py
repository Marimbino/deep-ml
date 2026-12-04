
import numpy as np
def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    data = np.asarray(vectors, dtype = float)
    n_obs = data.shape[1]
    centered = data - np.mean(data, axis=1, keepdims=True)
    cov_matrix = (centered @ centered.T) / (n_obs-1)
    return np.atleast_2d(cov_matrix).tolist()