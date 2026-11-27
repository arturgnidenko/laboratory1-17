def common_divisors(a, b):
    print(f"Спільні дільники чисел {a} і {b}:")
    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            print(i, end=" ")
    print()

def first_multiples(num, n):
    print(f"Перші {n} чисел, кратних {num}:")
    for i in range(1, n + 1):
        print(num * i, end=" ")
    print()

a = int(input("Введіть перше натуральне число: "))
b = int(input("Введіть друге натуральне число: "))
common_divisors(a, b)

num = int(input("Введіть число для пошуку кратних: "))
n = int(input("Введіть кількість кратних чисел N: "))
first_multiples(num, n)
