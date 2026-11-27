import math

a = float(input("Введіть початок діапазону a: "))
b = float(input("Введіть кінець діапазону b: "))
h = float(input("Введіть крок h: "))

x = a

while x <= b:
    x_curr = round(x, 6)
    if x_curr != 0:
        y = math.sin(x_curr + math.pi) + math.cos(x_curr + math.log(abs(x_curr)))
        print(f"x = {x_curr}   f(x) = {round(y, 6)}")
    else:
        print(f"x = {x_curr}   f(x) = не існує")
    x += h
