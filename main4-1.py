import math

x = float(input("Введіть значення x: "))

numerator = math.sin(x ** 2) - math.tan(x - 8)
denominator = math.log(abs(x ** 3 - math.sin(x)))

f = numerator / denominator
print(f"f({x}) = {f:.4f}")
