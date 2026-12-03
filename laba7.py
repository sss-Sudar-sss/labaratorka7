import random
import math

#1
def fill_vector(size):
    vec=[]
    for i in range(size):
        vec.append(random.randint(-10, 10))
    return vec

def scalar(v1, v2):
    if len(v1) != len(v2):
        raise ValueError("Векторы должны иметь одинаковую размерность.")
    result=0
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
    S1=scalar(X,Y)
    S2=scalar(A,B)
    print(f"S1 = (X, Y) = {S1}")
    print(f"S2 = (A, B) = {S2}")

#2
def input_int(value):
    while True:
        try:
            return int(input(value))
        except ValueError:
            print("Ошибка. Введите целое число.")

def SumRange(A, B):
    if A > B:
        return 0
    total=0
    for i in range(A, B+1):
        total += i
        return total

def task2():
    print("Задание 2")
    A = input_int("Введите A: ")
    B = input_int("Введите B: ")
    C = input_int("Введите C: ")
    s_AB=SumRange(A, B)
    s_BC = SumRange(B, C)
    print(f"Сумма от A до B: {s_AB}")
    print(f"Сумма от B до C: {s_BC}")

#3
def input_float(value):
    while True:
