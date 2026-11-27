import tkinter as tk
import os
import re

if not os.path.exists("sentence.txt"):
    with open("sentence.txt", "w", encoding="utf-8") as f:
        f.write("Програмування на мові пайтон розвиває логічне мислення студентів")


def sort_words_from_file():
    with open("sentence.txt", "r", encoding="utf-8") as f:
        sentence = f.read().strip()

    clean_sentence = re.sub(r"[^\w\s'-]", "", sentence)
    words = clean_sentence.split()
    sorted_words = sorted(words, key=str.lower)

    text_field.delete("1.0", tk.END)
    for word in sorted_words:
        text_field.insert(tk.END, word + "\n")


root = tk.Tk()
root.title("Сортування слів за алфавітом")
root.geometry("450x400")

frame = tk.Frame(root, padx=20, pady=20)
frame.pack(fill=tk.BOTH, expand=True)

btn_read = tk.Button(
    frame,
    text="Зчитати та відсортувати слова",
    font=("Arial", 12),
    command=sort_words_from_file
)
btn_read.pack(pady=(0, 15))

text_field = tk.Text(frame, font=("Arial", 12), width=35, height=15)
text_field.pack(fill=tk.BOTH, expand=True)

root.mainloop()
