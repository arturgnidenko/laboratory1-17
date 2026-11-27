import cube_module

edge = float(input("Введіть довжину ребра куба: "))

vol = cube_module.cube_volume(edge)
area = cube_module.cube_surface_area(edge)

print("Об'єм куба:", vol)
print("Площа поверхні куба:", area)
