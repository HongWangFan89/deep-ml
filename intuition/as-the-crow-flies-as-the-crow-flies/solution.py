import numpy as np

def distance(a, b):
    return np.sqrt(np.sum((np.array(a) - np.array(b)) ** 2))
