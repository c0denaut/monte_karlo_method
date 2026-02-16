import random
import numpy as np


class MonteKarlo:
    """
    Класс для оценки площади круга методом Монте-Карло.
    Генерирует случайные точки в квадрате и считает, сколько из них попало в круг.
    """

    def __init__(self, a, x0, y0, r, num_points, num_exp):
        """
        Инициализация параметров.

        Переменные на вход:
        a: сторона квадрата
        x0: x-координата центра круга
        y0: y-координата центра круга
        r: радиус круга
        num_points: количество точек внутри квадрата
        num_exp: количество экспериментов
        """

        self.a = a
        self.x0 = x0
        self.y0 = y0
        self.r = r
        self.num_points = num_points
        self.num_exp = num_exp
        self.value = []

    def experiment(self):
        """
        Метод, который реализует расчет соотношения точек, попавших внутрь круга, к числу точкам внутри квадрата
        """

        for i in range(self.num_exp):
            n = 0
            for j in range(self.num_points):
                x = self.a * random.random()
                y = self.a * random.random()
                distance = ((x - self.x0) ** 2 + (y - self.y0) ** 2) ** 0.5
                if distance < self.r:
                    n += 1
            S = (n / self.num_points) * (self.a ** 2)
            self.value.append(S)
            print(f"{i + 1:2d}: {S:.4f}")

        return self.value

    def exp_and_var(self):
        """
        Вычисление математического ожидания и дисперсии.
        """

        value_array = np.array(self.value)
        math_expectation = np.mean(value_array)
        variance = np.var(value_array)

        return math_expectation, variance
