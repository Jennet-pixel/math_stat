import numpy as np
from scipy.stats import chi2

x = np.array([1, 3, 5, 2, 4, 7, 6, 8])
n, alpha = len(x), 0.05

def bootci(est, x):
    return np.quantile([est(np.random.choice(x, len(x))) for _ in range(10000)], [0.025, 0.975])

v = (n - 1) * np.var(x, ddof=1) / chi2.ppf([1 - alpha / 2, alpha / 2], n - 1)
b = bootci(lambda x: np.var(x, ddof=1), x)

print("Chi-square variance:", v)
print("Chi-square std:", np.sqrt(v))
print("Bootstrap variance:", b)
print("Bootstrap std:", np.sqrt(b))
