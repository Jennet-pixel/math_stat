import numpy as np
import matplotlib.pyplot as plt

# задаем отсортированную выборку и назначаем уровень квантиля
x = np.sort([1, 3, 5, 2, 4, 7, 6, 8])
p = 0.5
#вычисляем квантиль,method='inverted_cdf'- поиск минимального значения, при котором ЭФР достигает или превышает p
q = np.quantile(x, p, method='inverted_cdf')

#строим ступенчатый график эфр
plt.step(
    np.r_[x[0] - 1, x, x[-1] + 1], #ось ох, np.r_ объединяет элементы и массивы в 1 массив
    np.r_[0, np.arange(1, len(x) + 1) / len(x), 1], #ось оу, на которой откложены значения эфр,
    #делим на длину чтобы получить накопленную долю элементов, не превыщающих x
    where='post' #отображение ступеньки справа от заданной точки
)

plt.axhline(p, color='red', linestyle='--')#отмечаем уровень квантиля p по оси oy
plt.axvline(q, color='green', linestyle='--')# по оси ох

plt.scatter(q, p, color='red') #точка пересечения

print(q)
plt.show()
