import numpy as np
from scipy.stats import skew, kurtosis

x = np.array([1, 3, 5, 2, 4, 7, 6, 8])

print("Mean:", np.mean(x))
print("Median:", np.median(x))
print("Variance:", np.var(x))
print("Corrected variance:", np.var(x, ddof=1))
print("Std:", np.std(x))
print("Corrected std:", np.std(x, ddof=1))
#fccbvtnhbz
print("Skewness:", skew(x, bias=False))
#эксцесс
print("Kurtosis:", kurtosis(x, bias=False))
