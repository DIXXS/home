# Практическая работа. Модуль 3. Циклы

# Задание 1. Заполненный квадрат
print("Задание 1. Заполненный квадрат")
n = int(input("Введи размер стороны квадрата: "))
for i in range(n):
    print("*" * n)

# Задание 2. Заполненный прямоугольник
print("\nЗадание 2. Заполненный прямоугольник")
h = int(input("Введи высоту прямоугольника: "))
w = int(input("Введи ширину прямоугольника: "))
for i in range(h):
    print("*" * w)

# Задание 3. Пустой квадрат (только границы)
print("\nЗадание 3. Пустой квадрат (границы)")
n = int(input("Введи размер стороны квадрата: "))
for i in range(n):
    if i == 0 or i == n - 1:
        print("*" * n)
    else:
        print("*" + " " * (n - 2) + "*")

# Задание 4. Пустой прямоугольник (только границы)
print("\nЗадание 4. Пустой прямоугольник (границы)")
h = int(input("Введи высоту прямоугольника: "))
w = int(input("Введи ширину прямоугольника: "))
for i in range(h):
    if i == 0 or i == h - 1:
        print("*" * w)
    else:
        print("*" + " " * (w - 2) + "*")

# Задание 5. Разбор числа через меню
print("\nЗадание 5. Разбор числа")
num = int(input("Введи число: "))
while True:
    print("\nМеню:")
    print("1 - количество цифр")
    print("2 - сумма цифр")
    print("3 - среднее арифметическое цифр")
    print("4 - количество нулей")
    print("0 - выход")
    a = int(input("Выбери пункт: "))

    if a == 0:
        break
    if a == 1:
        col = 0
        x = num
        if x == 0:
            col = 1
        else:
            while x != 0:
                col = col + 1
                x = x // 10
        print("Количество цифр:", col)
    if a == 2:
        s = 0
        x = num
        if x == 0:
            s = 0
        else:
            while x != 0:
                s = s + x % 10
                x = x // 10
        print("Сумма цифр:", s)
    if a == 3:
        s = 0
        col = 0
        x = num
        if x == 0:
            col = 1
        else:
            while x != 0:
                s = s + x % 10
                col = col + 1
                x = x // 10
        print("Среднее арифметическое:", s / col)
    if a == 4:
        nol = 0
        x = num
        if x == 0:
            nol = 1
        else:
            while x != 0:
                if x % 10 == 0:
                    nol = nol + 1
                x = x // 10
        print("Количество нулей:", nol)

# Задание 6. Шахматная доска
print("\nЗадание 6. Шахматная доска")
k = int(input("Введи размер клеточки: "))
for i in range(8 * k):
    for j in range(8):
        if (i // k + j) % 2 == 0:
            print("*" * k, end="")
        else:
            print("-" * k, end="")
    print()

# Задание 7. Таблица умножения (проверка знаний)
print("\nЗадание 7. Таблица умножения")
import random
print("Выбери уровень (1 - легкий, 2 - средний, 3 - сложный):")
lvl = int(input("Твой выбор: "))
if lvl == 1:
    vopros = 5
    a = 10
else:
    if lvl == 2:
        vopros = 10
        a = 50
    else:
        vopros = 15
        a = 100
otv = 0
for i in range(vopros):
    m = random.randint(1, 9)
    n = random.randint(1, 9)
    print(m, "*", n, "=", end=" ")
    r = int(input())
    if r == m * n:
        otv = otv + 1
print("Правильных ответов:", otv, "из", vopros)
if otv == vopros:
    print("Оценка: 5")
else:
    if otv >= vopros * 0.7:
        print("Оценка: 4")
    else:
        if otv >= vopros * 0.5:
            print("Оценка: 3")
        else:
            print("Оценка: 2")

# Задание 8. Ромб из звездочек
print("\nЗадание 8. Ромб")
n = int(input("Введи половину размера ромба: "))
for i in range(n):
    print(" " * (n - i - 1) + "*" * (2 * i + 1))
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))