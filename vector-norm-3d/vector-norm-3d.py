import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    arr = np.asarray(v)
    return np.linalg.norm(arr, axis=-1)
    pass