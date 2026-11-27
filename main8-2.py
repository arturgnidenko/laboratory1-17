import random

matrix = []
for i in range(3):
    row = []
    for j in range(3):
        row.append(random.randint(0, 30))
    matrix.append(row)

print("Вихідний масив 3x3:")
for row in matrix:
    print(row)

new_matrix = []
for i in range(3):
    row = []
    for j in range(3):
        row.append(matrix[i][j] + matrix[i][j] * 2)
    new_matrix.append(row)

print("Новий масив (вихідний + вихідний * 2):")
for row in new_matrix:
    print(row)

corners_product = new_matrix[0][0] * new_matrix[0][2] * new_matrix[2][0] * new_matrix[2][2]
print("Добуток кутових елементів:", corners_product)
