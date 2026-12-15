import numpy as np

def geometric_pmf_mean(k: list, p: float) -> dict:
    """
    Returns a dictionary with pmf and mean.
    """
    # Write code here
    k = np.array(k, dtype = float) 
    mean = 1 / p
    pmf = (1 -p) ** (k-1) * p
    result = {
        "pmf" : pmf, 
        "mean" : mean,
    }
    return result