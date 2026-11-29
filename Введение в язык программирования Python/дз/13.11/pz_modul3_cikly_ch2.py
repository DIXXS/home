# Модуль 3. Циклы. Часть 2
# 4 задания подряд

# Задание 1
print("== Задание 1 ==")
a = int(input("Введи первое число: "))
b = int(input("Введи второе число: "))

if a > b:
    t = a
    a = b
    b = t

s_chet = 0
k_chet = 0
s_nech = 0
k_nech = 0
s_9 = 0
k_9 = 0

for i in range(a, b + 1):
    if i % 2 == 0:
        s_chet = s_chet + i
        k_chet = k_chet + 1
    else:
        s_nech = s_nech + i
        k_nech = k_nech + 1
    if i % 9 == 0:
        s_9 = s_9 + i
        k_9 = k_9 + 1

print("Сумма четных:", s_chet)
if k_chet > 0:
    print("Среднее четных:", s_chet / k_chet)
else:
    print("Четных нет")

print("Сумма нечетных:", s_nech)
if k_nech > 0:
    print("Среднее нечетных:", s_nech / k_nech)
else:
    print("Нечетных нет")

print("Сумма кратных 9:", s_9)
if k_9 > 0:
    print("Среднее кратных 9:", s_9 / k_9)
else:
    print("Кратных 9 нет")

# Задание 2
print()
print("== Задание 2 ==")
n = int(input("Длина линии: "))
s = input("Символ: ")

for i in range(n):
    print(s)

# Задание 3
print()
print("== Задание 3 ==")
while True:
    x = int(input("Введи число: "))
    if x == 7:
        print("Good bye!")
        break
    if x > 0:
        print("Number is positive")
    elif x < 0:
        print("Number is negative")
    else:
        print("Number is equal to zero")

# Задание 4
print()
print("== Задание 4 ==")
sm = 0
first = True
while True:
    x = int(input("Введи число: "))
    if x == 7:
        print("Good bye!")
        break
    sm = sm + x
    if first:
        mx = x
        mn = x
        first = False
    else:
        if x > mx:
            mx = x
        if x < mn:
            mn = x

print("Сумма:", sm)
if first:
    print("Чисел не было")
else:
    print("Максимум:", mx)
    print("Минимум:", mn)