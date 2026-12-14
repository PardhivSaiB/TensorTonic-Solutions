import numpy as np


def matrix_normalization(
    matrix: list, axis=None, norm_type: str = "l2"
) -> np.ndarray:
  """Returns a NumPy array with the same shape as matrix."""
  arr = np.asarray(matrix, dtype=float)
  abs_arr = np.abs(arr)

  if norm_type == "l1":
    norms = np.sum(abs_arr, axis=axis, keepdims=True)
  elif norm_type == "l2":
    norms = np.sqrt(np.sum(arr**2, axis=axis, keepdims=True))
  elif norm_type == "max":
    norms = np.max(abs_arr, axis=axis, keepdims=True)
  else:
    raise ValueError("norm_type must be 'l1', 'l2', or 'max'")

  return np.where(norms == 0, 0.0, arr / np.where(norms == 0, 1.0, norms))
