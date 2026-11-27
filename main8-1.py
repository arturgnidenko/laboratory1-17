import random

n = int(input("Введіть число N (не менше 3): "))

arr = []
for i in range(1, n + 1):
    arr.append(0.5 ** i)

for i in range(n):
    arr.append(round(random.uniform(-1, 3), 2))

print("Початковий масив:", arr)

arr.sort(reverse=True)
print("Відсортований за спаданням:", arr)

result = arr[2:-2]
print("Після видалення 2 найбільших і 2 найменших:", result)
