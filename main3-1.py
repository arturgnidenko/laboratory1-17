num = int(input("Введіть трицифрове число: "))

first_digit = abs(num) // 100
last_digit = abs(num) % 10
diff = first_digit - last_digit

print(f"Різниця першої ({first_digit}) і останньої ({last_digit}) цифр: {diff}")
