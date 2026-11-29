import random

# заполняем два списка случайными числами
a = []
b = []
for i in range(10):
    a.append(random.randint(1, 15))
    b.append(random.randint(1, 15))

print("Первый список:", a)
print("Второй список:", b)

# 1) третий список - все элементы обоих
c = a + b
print("\nВсе элементы обоих списков:", c)

# 2) без повторений
d = []
for x in c:
    if x not in d:
        d.append(x)
print("Без повторений:", d)

# 3) общие для двух списков
e = []
for x in a:
    if x in b and x not in e:
        e.append(x)
print("Общие элементы:", e)

# 4) только уникальные элементы каждого списка
f = []
for x in a:
    if x not in b and x not in f:
        f.append(x)
g = []
for x in b:
    if x not in a and x not in g:
        g.append(x)
print("Уникальные из первого:", f)
print("Уникальные из второго:", g)

# 5) только мин и макс каждого списка
print("Мин и макс первого:", min(a), max(a))
print("Мин и макс второго:", min(b), max(b))