import numpy as np

def matrix_trace(A: list) -> float:
    """Returns the trace as a float."""
    A = np.asarray(A)
    row = len(A)
    col = len(A[0])
    trace = 0.0
    
    for i in range(min(row, col)):
        trace += float(A[i][i])
        
    return trace
