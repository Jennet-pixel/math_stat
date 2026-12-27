#оценка параметра по заданной выборки для плотности распределения, заданной отдельной функцией метод ммп

import numpy as np
from scipy.optimize import minimize 
from scipy.stats import norm

#функция, реализующая ммп
def MLE(pdf, x, p0):
    def loss(p):
        return -np.sum(np.log(pdf(x, p))) #Меняем знак логарифма правдоподобия,чтобы заменить задачу максимизации задачей минимизации
    return minimize(loss, p0).x #вектор оценок неизвестных параметров распределения, при которых функция потерь достигает найденного минимума.

def pdf(x, p):
    return norm.pdf(x, loc=p[0], scale=p[1])

x = np.array([1, 3, 5, 2, 4, 7, 6, 8])
p0 = [0, 1]

p_est = MLE(pdf, x, p0)
print(p_est)
