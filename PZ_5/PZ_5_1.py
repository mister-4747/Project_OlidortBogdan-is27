# С помощью функций получить вертикальную и горизонтальную линии.
# Линия проводится многократной печатью символа.
# Заключить слово в рамку из полученных линий.
def horizontal(n, symbol):
    i = 0
    while i < n:
        print(symbol, end='')
        i += 1
    print()


def vertical(symbol, text):
    print(symbol, text, symbol)


word = input("Введите слово: ")
while word == '':
    print("Неправильно ввели!")
    word = input("Введите слово: ")

space = ' ' * len(word)
horizontal(len(word) + 4, '*')
vertical('*', space)
vertical('*', word)
vertical('*', space)
horizontal(len(word) + 4, '*')
