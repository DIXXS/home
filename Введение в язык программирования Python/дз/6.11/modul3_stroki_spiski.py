import random

a = []
for i in range(15):
    a.append(random.randint(-20, 20))

print("Исходный список:", a)

# Задание 1
s_otr = 0
for x in a:
    if x < 0:
        s_otr = s_otr + x
print("Сумма отрицательных:", s_otr)

s_chet = 0
s_nech = 0
for x in a:
    if x % 2 == 0:
        s_chet = s_chet + x
    else:
        s_nech = s_nech + x
print("Сумма четных:", s_chet)
print("Сумма нечетных:", s_nech)

pr = 1
for i in range(len(a)):
    if i % 3 == 0:
        pr = pr * a[i]
print("Произведение элементов с индексами кратными 3:", pr)

# произведение элементов между минимальным и максимальным
im = a.index(min(a))
iM = a.index(max(a))
if im > iM:
    im, iM = iM, im
pr2 = 1
for i in range(im + 1, iM):
    pr2 = pr2 * a[i]
print("Произведение элементов между мин и макс:", pr2)

# сумма между первым и последним положительными
pfirst = -1
plast = -1
for i in range(len(a)):
    if a[i] > 0:
        if pfirst == -1:
            pfirst = i
        plast = i
s2 = 0
for i in range(pfirst + 1, plast):
    s2 = s2 + a[i]
print("Сумма между первым и последним положительными:", s2)

# Задание 2
chet = []
nech = []
otr = []
pol = []
for x in a:
    if x % 2 == 0:
        chet.append(x)
    else:
        nech.append(x)
    if x < 0:
        otr.append(x)
    if x > 0:
        pol.append(x)
print("\nЧетные:", chet)
print("Нечетные:", nech)
print("Отрицательные:", otr)
print("Положительные:", pol)