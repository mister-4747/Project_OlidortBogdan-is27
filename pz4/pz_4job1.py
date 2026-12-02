# Даны целые положительные числа N и K.
# Найти сумму 1^K + 2^K + ... + N^K.
n = input("Введите N: ")
while type(n) != int:
    try:
        n = int(n)
        if n <= 0:
            raise ValueError
    except ValueError:
        print("Неправильно ввели!")
        n = input("Введите N: ")

k = input("Введите K: ")
while type(k) != int:
    try:
        k = int(k)
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Неправильно ввели!")
        k = input("Введите K: ")

s = 0
i = 1
while i <= n:
    s += i ** k
    i += 1

print("Сумма:", s)
