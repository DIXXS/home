# модуль 5 функции часть 1

# 1. выводит текст
def text():
    print("Don't let the noise of others' opinions")
    print("drown out your own inner voice.")
    print("Steve Jobs")


# 2. нечетные числа между двумя
def odd(a, b):
    for i in range(a, b + 1):
        if i % 2 == 1:
            print(i)


# 3. линия из символа, горизонтальная или вертикальная
def line(n, d, s):
    if d == "gor":
        print(s * n)
    else:
        for i in range(n):
            print(s)


# 4. максимум из четырех
def max4(a, b, c, d):
    m = a
    if b > m:
        m = b
    if c > m:
        m = c
    if d > m:
        m = d
    return m


# 5. сумма чисел в диапазоне
def summ(a, b):
    s = 0
    for i in range(a, b + 1):
        s = s + i
    return s


# 6. простое ли число
def prost(x):
    if x < 2:
        return False
    for i in range(2, x):
        if x % i == 0:
            return False
    return True


# 7. счастливое ли шестизначное число
def happy(x):
    a = str(x)
    s1 = int(a[0]) + int(a[1]) + int(a[2])
    s2 = int(a[3]) + int(a[4]) + int(a[5])
    if s1 == s2:
        return True
    else:
        return False


text()
a = int(input("первое число: "))
b = int(input("второе число: "))
odd(a, b)

line(5, "gor", "#")
line(4, "vert", "*")

print(max4(3, 7, 2, 9))
print(summ(1, 5))
print(prost(7))
print(prost(8))
print(happy(123420))
print(happy(123421))