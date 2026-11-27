import random

C = set()
while len(C) < 5:
    C.add(round(random.uniform(0.7, 150), 1))

raw = input("Введіть дійсні числа для множини D через пробіл: ")
D = set(float(x) for x in raw.split())

print("Множина C:", C)
print("Множина D:", D)
print("Сума (об'єднання) множин C і D:", C | D)
print("Різниця множин C і D:", C - D)
