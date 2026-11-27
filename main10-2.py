import os

current_drive = os.path.splitdrive(os.getcwd())[0] + "\\"
print("Пошук на диску", current_drive)

found = False
for root, dirs, files in os.walk(current_drive):
    if "input.txt" in files:
        print("Знайдено:", os.path.join(root, "input.txt"))
        found = True

if not found:
    print("Файл input.txt на поточному диску не знайдено.")
