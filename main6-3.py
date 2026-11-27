import math

a = float(input("Введіть початок діапазону a: "))
b = float(input("Введіть кінець діапазону b: "))
h = float(input("Введіть крок h: "))

args = []
funcs = []
x = a

while x <= b + 1e-9:
    x_curr = round(x, 6)
    if x_curr != 0:
        y = round(math.sin(x_curr + math.pi) + math.cos(x_curr + math.log(abs(x_curr))), 6)
        args.append(x_curr)
        funcs.append(y)
    x += h

table = [args, funcs]

print("Вкладений список:", table)
print("Сума значень функції:", round(sum(funcs), 6))
