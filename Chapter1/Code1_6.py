import numpy as np

def compute_output(w, x):
    z = np.dot(w, x)

    return np.sign(z)