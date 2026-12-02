# Дан список A размера N. Сформировать новый список B того же размера:
# BK = 2 * AK, если AK < 5, и AK / 2 в противном случае.
import random

n = int(input('Введите размер списка: '))
a = []
i = 0
while i < n:
    a.append(random.randint(1, 10))
    i += 1

print('Исходный список:', a)

b = []
i = 0
while i < n:
    if a[i] < 5:
        b.append(2 * a[i])
    else:
        b.append(a[i] / 2)
    i += 1

print('Результирующий список:', b)
