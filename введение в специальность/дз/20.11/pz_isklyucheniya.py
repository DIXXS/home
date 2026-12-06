# домашнее задание по исключениям

# задача 1 число или текст
print("Задача 1")
try:
    x = int(input("Введи целое число: "))
    print(x * x)
except ValueError:
    print("Введите целое число")

# задача 2 безопасное деление
print("Задача 2")
try:
    a = int(input("Введи первое число: "))
    b = int(input("Введи второе число: "))
    print(a / b)
except ValueError:
    print("Нужно ввести два целых числа")
except ZeroDivisionError:
    print("На ноль делить нельзя")

# задача 3 день недели
print("Задача 3")
dni = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]

try:
    n = int(input("Введи номер дня от 1 до 7: "))
    if n < 1 or n > 7:
        raise IndexError
    print(dni[n - 1])
except ValueError:
    print("Введите номер дня")
except IndexError:
    print("Нет такого дня")
finally:
    print("Проверка завершена")