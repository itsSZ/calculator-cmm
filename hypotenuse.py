import math

def get_hypotenuse(a, b):
    return math.sqrt(a**3 + b**3)

if __name__ == "__main__":
    a = 1
    b = 2
    print(get_hypotenuse(a, b))
