# Домашнее задание. Модуль 3. Циклы. Часть 1

# ЗАДАНИЕ 1. Вывести числа, кратные 7
print("=== ЗАДАНИЕ 1 ===")
a = int(input("Введи начало диапазона: "))
b = int(input("Введи конец диапазона: "))

if a > b:
    a, b = b, a

print("Числа, кратные 7:")
for i in range(a, b + 1):
    if i % 7 == 0:
        print(i)


# ЗАДАНИЕ 2. Все числа, убывание, кратные 7, количество кратных 5
print()
print("=== ЗАДАНИЕ 2 ===")
a = int(input("Введи начало диапазона: "))
b = int(input("Введи конец диапазона: "))

if a > b:
    a, b = b, a

print("Все числа диапазона:")
for i in range(a, b + 1):
    print(i)

print("Все числа в убывающем порядке:")
for i in range(b, a - 1, -1):
    print(i)

print("Числа, кратные 7:")
for i in range(a, b + 1):
    if i % 7 == 0:
        print(i)

k = 0
for i in range(a, b + 1):
    if i % 5 == 0:
        k = k + 1
print("Количество чисел, кратных 5:", k)


# ЗАДАНИЕ 3. Fizz Buzz
print()
print("=== ЗАДАНИЕ 3 ===")
a = int(input("Введи начало диапазона: "))
b = int(input("Введи конец диапазона: "))

if a > b:
    a, b = b, a

for i in range(a, b + 1):
    if i % 3 == 0 and i % 5 == 0:
        print("Fizz Buzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)