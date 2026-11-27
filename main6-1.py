import math

a = float(input("Введіть початок діапазону a: "))
b = float(input("Введіть кінець діапазону b: "))
h = float(input("Введіть крок h: "))

n = int(round((b - a) / h))

for i in range(n + 1):
    x = round(a + i * h, 6)
    if x != 0:
        y = math.sin(x + math.pi) + math.cos(x + math.log(abs(x)))
        print(f"x = {x}   f(x) = {round(y, 6)}")
    else:
        print(f"x = {x}   f(x) = не існує")
