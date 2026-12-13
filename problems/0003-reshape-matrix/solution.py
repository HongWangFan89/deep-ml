import numpy as np

def reshape_matrix(a, new_shape):
    try:
        return np.reshape(a, new_shape).tolist()
    except ValueError:
        return []
    
    return reshaped_matrix