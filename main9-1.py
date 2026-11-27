import math

X = (2, -5, 1, 8, 0)
Y = (3, 1, -2, 6, 4)
Z = (6, 4, 2, 0, -3)

distances = []
for i in range(len(X)):
    d = round(math.sqrt(X[i]**2 + Y[i]**2 + Z[i]**2), 2)
    distances.append(d)

print("Відстані до центра координат:", distances)

min_index = distances.index(min(distances))
print("Індекс найближчої точки:", min_index)

max_index = distances.index(max(distances))
print("Координати найдальшої точки:", (X[max_index], Y[max_index], Z[max_index]))
