import math

r = float(input("Введіть радіус циліндра (r): "))
h = float(input("Введіть висоту циліндра (h): "))

volume = math.pi * (r ** 2) * h
surface_area = 2 * math.pi * r * (r + h)

print(f"Об'єм циліндра: {volume:.2f}")
print(f"Площа повної поверхні циліндра: {surface_area:.2f}")
