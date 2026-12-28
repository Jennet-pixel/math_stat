# Построить ДИ для дисперсии и СКО
import numpy as np
from scipy.stats import chi2

x = np.array([1, 3, 5, 2, 4, 7, 6, 8])
n, alpha = len(x), 0.05

# Бутстреп
def bootci(est, x):
    # Генерируем 10000 выборок с возвращением,
    # вычисляем оценки параметра и находим их квантили
    return np.quantile(
        [est(np.random.choice(x, len(x))) for _ in range(10000)],
        [alpha / 2, 1 - alpha / 2]
    )

# ДИ для дисперсии через распределение хи-квадрат
v = (n - 1) * np.var(x, ddof=1) / chi2.ppf(
    [1 - alpha / 2, alpha / 2], n - 1
)

# ДИ для дисперсии методом бутстрепа
b = bootci(lambda x: np.var(x, ddof=1), x)

# Для получения ДИ стандартного отклонения
# извлекаем корни из границ ДИ дисперсии
print("Chi-square variance:", v)
print("Chi-square std:", np.sqrt(v))
print("Bootstrap variance:", b)
print("Bootstrap std:", np.sqrt(b))
