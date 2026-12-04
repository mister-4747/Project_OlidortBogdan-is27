# Описать функцию TrianglePS(a), вычисляющую по стороне a равностороннего
# треугольника его периметр P = 3*a и площадь S = a^2 * sqrt(3) / 4.
# С помощью этой функции найти периметры и площади трех равносторонних
# треугольников с данными сторонами.
import math


def TrianglePS(a):
    p = 3 * a
    s = a ** 2 * math.sqrt(3) / 4
    return p, s


i = 1
while i <= 3:
    a = input(f"Введите сторону треугольника {i}: ")
    try:
        a = float(a)
        if a <= 0:
            raise ValueError
    except ValueError:
        print("Неправильно ввели!")
        continue
    p, s = TrianglePS(a)
    print("Периметр:", p, "Площадь:", s)
    i += 1
