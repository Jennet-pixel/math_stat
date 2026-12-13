import numpy as np
from scipy.stats import norm, t, kstwo

x = np.array([1, 3, 5, 2, 4, 7, 6, 8])
n, m = len(x), x.mean()
s = x.std(ddof=1) / np.sqrt(n)
q = 0.95

method = int(input("1 - Normal, 2 - Student, 3 - Hora-Hora: "))

if method == 1:
    d = norm.ppf((1 + q) / 2) * s
elif method == 2:
    d = t.ppf((1 + q) / 2, n - 1) * s
elif method == 3:
    a, b = map(float, input("Distribution bounds: ").split())
    d = (b - a) * kstwo.ppf(q, n)

print(m - d, m + d)
