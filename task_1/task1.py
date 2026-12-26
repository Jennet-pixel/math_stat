import numpy as np
import matplotlib.pyplot as plt

x = np.sort([1, 3, 5, 2, 4, 7, 6, 8])
p = 0.5

q = np.quantile(x, p, method='inverted_cdf')

plt.step(
    np.r_[x[0] - 1, x, x[-1] + 1],
    np.r_[0, np.arange(1, len(x) + 1) / len(x), 1],
    where='post'
)

plt.axhline(p, color='red', linestyle='--')
plt.axvline(q, color='green', linestyle='--')

plt.scatter(q, p, color='red')

print(q)
plt.show()
