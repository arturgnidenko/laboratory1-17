import os
from collections import Counter
import matplotlib.pyplot as plt

if not os.path.exists("numbers.txt"):
    with open("numbers.txt", "w", encoding="utf-8") as f:
        f.write("4 7 2 4 9 7 4 1 2 7 7 5 9 4 2 8 7 1 4 6 1 1 1")

with open("numbers.txt", "r", encoding="utf-8") as f:
    numbers = [int(num) for num in f.read().split()]

counts = Counter(numbers)
sorted_items = sorted(counts.items())
values = [item[0] for item in sorted_items]
frequencies = [item[1] for item in sorted_items]

plt.figure(figsize=(8, 5))
plt.bar([str(v) for v in values], frequencies, color="steelblue", edgecolor="black")

plt.title("Гістограма частот чисел у масиві")
plt.xlabel("Числа з масиву")
plt.ylabel("Частота (кількість повторень)")
plt.yticks(range(0, max(frequencies) + 2))
plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.show()
