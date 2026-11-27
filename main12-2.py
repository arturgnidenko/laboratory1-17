def swap_cipher(text):
    chars = list(text)
    for i in range(0, len(chars) - 1, 2):
        chars[i], chars[i + 1] = chars[i + 1], chars[i]
    return "".join(chars)

message = input("Введіть повідомлення: ")

encrypted = swap_cipher(message)
print("Зашифроване повідомлення:", encrypted)

decrypted = swap_cipher(encrypted)
print("Розшифроване повідомлення:", decrypted)
