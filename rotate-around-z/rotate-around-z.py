import numpy as np


def rotate_around_z(points: list, theta: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as points.
    """
    points = np.asarray(points, dtype=float)
    is_1d = points.ndim == 1

    # Temporarily reshape a single 1D point into a 2D array of shape (1, 3)
    if is_1d:
        points = points.reshape(1, -1)

    new = [0.0] * len(points)
    cos_t = np.cos(theta)
    sin_t = np.sin(theta)

    for i in range(len(points)):
        x, y, z = points[i]
        new_x = x * cos_t - y * sin_t
        new_y = x * sin_t + y * cos_t
        new[i] = [new_x, new_y, z]

    result = np.array(new)

    # Restore original 1D shape if input was a single point
    return result[0] if is_1d else result
