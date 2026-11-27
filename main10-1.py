with open("story.txt", "r", encoding="utf-8") as file:
    text = file.read()

vowels_list = "aeiouyAEIOUY"
vowels = 0
consonants = 0
digits = 0

for ch in text:
    if ch.isalpha():
        if ch in vowels_list:
            vowels += 1
        else:
            consonants += 1
    elif ch.isdigit():
        digits += 1

print("Кількість голосних:", vowels)
print("Кількість приголосних:", consonants)
print("Кількість цифр:", digits)
