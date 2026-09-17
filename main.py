import math

# --- ЗАВДАННЯ 1: Обчислення функції f(x) ---
print("--- ЗАВДАННЯ 1 ---")
x = float(input("Введіть значення x: "))

if x >= 5:
    result = -9 + math.log(x) + math.sqrt(x)
elif -0.5 < x < 5:
    result = math.cos(x) + math.sin(2 * x)
else:
    result = abs(-(x**2) + 2 * (x**(-x)))

print(f"Результат f(x) = {result}\n")
