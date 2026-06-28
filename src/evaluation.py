import numpy as np

def evaluate(b, i):
    return {
        "mae": float(np.mean(np.abs(b-i))),
        "corr": float(np.corrcoef(b,i)[0,1])
    }