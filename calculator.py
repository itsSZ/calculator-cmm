import math

def get_hypotenuse(a, b):
    return math.hypot(a, b)

def get_area(a, b):
    return a * b / 2

if __name__ == "__main__":
    a = int(input("Введите a:\n"))
    b = int(input("Введите b:\n"))
    print("c =", get_hypotenuse(a, b))
    print("S =", get_area(a, b))
