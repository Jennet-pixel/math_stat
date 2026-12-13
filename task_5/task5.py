import numpy as np

def bootci(est, x):
    samples = [est(np.random.choice(x, len(x), replace=True)) for _ in range(10000)]
    return np.quantile(samples, [0.025, 0.975])

x = np.array([1, 3, 5, 2, 4, 7, 6, 8])

cint = bootci(np.mean, x)
print(cint)
