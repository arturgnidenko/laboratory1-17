import csv

with open("rain.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["День", "Опади"])
    sample_data = [
        [1, 5.2], [2, 0.0], [3, 12.4], [4, 3.1], [5, 0.0],
        [6, 8.5], [7, 15.0], [8, 2.0], [9, 0.0], [10, 6.8]
    ]
    writer.writerows(sample_data)

days = []
precip = []

with open("rain.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        days.append(int(row[0]))
        precip.append(float(row[1]))

total = sum(precip)
average = total / len(precip)

print("Сумарна кількість опадів:", round(total, 2))
print("Середньомісячна кількість опадів:", round(average, 2))
print("Дні, коли опади перевищували середньомісячні:")

for i in range(len(days)):
    if precip[i] > average:
        print(f"День {days[i]}: {precip[i]} мм")
