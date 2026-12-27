# построение ядерной оценки плотности KDE
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde

x = [1, 3, 5, 2, 4, 7, 6, 8]
#задаем равномерно расположенную последовательност, ось ox
t = np.linspace(min(x) - 3, max(x) + 3, 1000)
#gaussian_kde(x) - создает оценку плотности выборки
kde = gaussian_kde(x)
#вычисляем значения оцененной плотности для каждой точки,ось oy
y = kde(t)

plt.plot(t, y)
plt.show()
