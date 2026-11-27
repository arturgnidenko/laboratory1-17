import math

t = float(input("Введіть значення t (t > 0): "))
n = float(input("Введіть значення n: "))
k = float(input("Введіть значення k: "))

s = 4.17 * math.sqrt(t) - math.sin(math.pi * n + math.pi / 7) + math.exp(k / t + n)
print(f"S = {s:.4f}")
