import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde

x = [1, 3, 5, 2, 4, 7, 6, 8]
t = np.linspace(min(x) - 3, max(x) + 3, 1000)

plt.plot(t, gaussian_kde(x)(t))
plt.show()
