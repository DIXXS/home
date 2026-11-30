# домашнее задание модуль 3 циклы часть 1

# задание 1 числа кратные 7
print("Задание 1")
x = int(input("начало диапазона: "))
y = int(input("конец диапазона: "))

if x > y:
    v = x
    x = y
    y = v

for i in range(x, y + 1):
    if i % 7 == 0:
        print(i)


print("Задание 2")
x = int(input("начало диапазона: "))
y = int(input("конец диапазона: "))

if x > y:
    v = x
    x = y
    y = v

print("все числа диапазона")
for i in range(x, y + 1):
    print(i)

print("в убывающем порядке")
for i in range(y, x - 1, -1):
    print(i)

print("числа кратные 7")
for i in range(x, y + 1):
    if i % 7 == 0:
        print(i)

k = 0
for i in range(x, y + 1):
    if i % 5 == 0:
        k = k + 1
print("количество кратных 5 =", k)


print("Задание 3")
x = int(input("начало диапазона: "))
y = int(input("конец диапазона: "))

if x > y:
    v = x
    x = y
    y = v

for i in range(x, y + 1):
    if i % 3 == 0 and i % 5 == 0:
        print("Fizz Buzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)