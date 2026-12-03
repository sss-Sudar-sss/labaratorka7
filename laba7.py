import random
import math


# 1
def fill_vector(size):
    vec = []
    for i in range(size):
        vec.append(random.randint(-10, 10))
    return vec


def scalar(v1, v2):
    if len(v1) != len(v2):
        raise ValueError("Векторы должны иметь одинаковую размерность.")
    result = 0
    for i in range(len(v1)):
        result += v1[i] * v2[i]
    return result


def task1():
    print("Задание 1")
    A = fill_vector(15)
    B = fill_vector(15)
    X = fill_vector(10)
    Y = fill_vector(10)
    print("A =", A)
    print("B =", B)
    print("X =", X)
    print("Y =", Y)
    S1 = scalar(X, Y)
    S2 = scalar(A, B)
    print(f"S1 = (X, Y) = {S1}")
    print(f"S2 = (A, B) = {S2}")


# 2
def input_int(value):
    while True:
        try:
            return int(input(value))
        except ValueError:
            print("Ошибка. Введите целое число.")


def SumRange(A, B):
    if A > B:
        return 0
    total = 0
    for i in range(A, B + 1):
        total += i
        return total


def task2():
    print("Задание 2")
    A = input_int("Введите A: ")
    B = input_int("Введите B: ")
    C = input_int("Введите C: ")
    s_AB = SumRange(A, B)
    s_BC = SumRange(B, C)
    print(f"Сумма от A до B: {s_AB}")
    print(f"Сумма от B до C: {s_BC}")


# 3
def input_float(value):
    while True:
        try:
            return float(input(value))
        except ValueError:
            print("Ошибка. Нужно ввести число.")


def input_non_negative_float(prompt):
    while True:
        value = input_float(prompt)
        if value >= 0:
            return value
        print("  Ошибка: число должно быть неотрицательным.")


def input_positive_int(prompt):
    while True:
        value = input_int(prompt)
        if value > 0:
            return value
        print("  Ошибка: число должно быть положительным.")


def sqrt_rec(a, n):
    if n <= 0:
        return 1 + a / 2
    x_prev = sqrt_rec(a, n - 1)
    return 0.5 * (x_prev + a / x_prev)


def task3():
    print("Задание 3")
    a = input_non_negative_float("Введите a (a >= 0): ")
    n = input_positive_int("Введите число итераций n: ")
    if a == 0:
        print("sqrt(0) = 0")
        return
    root = sqrt_rec(a, n)
    print(f"Приближённое значение sqrt({a}) = {root}")
    print(f"Точное значение math.sqrt({a}) = {math.sqrt(a)}")


def main():
    print("Добрый день! Лабораторная работа 7 (вариант 11)")
    while True:
        print("Меню:")
        print("1. Запустить задание 1")
        print("2. Запустить задание 2")
        print("3. Запустить задание 3")
        print("0. Выход")
        choice = input("Выберите пункт меню (только цифра): ")
        if choice == "1":
            task1()
        elif choice == "2":
            task2()
        elif choice == "3":
            task3()
        elif choice == "0":
            print("Работа завершена.")
            print("Хорошего дня!")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")


main()
