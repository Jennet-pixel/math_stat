import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

def MLE(pdf, x, p0):
    return minimize(lambda p: -np.sum(np.log(pdf(x, p))), p0, method='Nelder-Mead').x

def pdf(t, p):
    return norm.pdf(t, loc=p[0], scale=p[1])

x = np.array([1, 3, 5, 2, 4, 7, 6, 8])
p0 = [0, 1]

p_est = MLE(pdf, x, p0)
print(p_est)
