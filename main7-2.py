path = input("Введіть шлях до файлу: ")

parts = path.split("\\")

print("Шлях у стовпчик:")
for part in parts:
    print(part)

full_name = parts[-1]
name, ext = full_name.rsplit(".", 1)

print("Назва файлу:", name)
print("Розширення файлу:", ext)
