text = input("Введіть рядок символів: ")

checked = []

for ch in text:
    if ch not in checked:
        print(f"'{ch}': {text.count(ch)}")
        checked.append(ch)
