import numpy as np
from scipy.stats import norm, beta

x = np.sort([1, 3, 5, 2, 4, 7, 6, 8])
n, alpha = len(x), 0.05
q = float(input("Quantile probability: "))
method = int(input("1 - Normal, 2 - Beta: "))

if method == 1:
    d = norm.ppf(1 - alpha / 2) * np.sqrt(n * q * (1 - q))
    l = max(0, int(np.floor(n * q - d)))
    r = min(n + 1, int(np.ceil(n * q + d)) + 1)
elif method == 2:
    k = np.arange(1, n + 1)
    l = np.sum(beta.ppf(1 - alpha / 2, k, n + 1 - k) <= q)
    r = np.sum(beta.ppf(alpha / 2, k, n + 1 - k) < q) + 1

print(np.r_[-np.inf, x, np.inf][[l, r]])
