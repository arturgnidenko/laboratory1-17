x = float(input("Введіть довжину ребра куба x: "))
px = float(input("Введіть координату X точки: "))
py = float(input("Введіть координату Y точки: "))
pz = float(input("Введіть координату Z точки: "))

half = x / 2

if x > 0 and abs(px) <= half and abs(py) <= half and abs(pz) <= half:
    print("Точка належить кубу")
else:
    print("Точка не належить кубу")
