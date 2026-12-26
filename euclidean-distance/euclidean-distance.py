
import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    x = np.asarray(x)
    y = np.asarray(y)
    diff = x - y
    return float(np.sqrt(np.dot(diff, diff)))
