import tkinter as tk
import json
import os

if not os.path.exists("dictionary.json"):
    sample_dict = {
        "привіт": "hello",
        "світ": "world",
        "програмування": "programming",
        "комп'ютер": "computer",
        "код": "code",
        "книга": "book",
        "вікно": "window",
        "словник": "dictionary",
        "мова": "language",
        "навчання": "studying"
    }
    with open("dictionary.json", "w", encoding="utf-8") as f:
        json.dump(sample_dict, f, ensure_ascii=False, indent=4)

with open("dictionary.json", "r", encoding="utf-8") as f:
    dictionary = json.load(f)


def translate_word():
    word = entry_word.get().strip().lower()
    translation = dictionary.get(word, "Переклад не знайдено")
    label_result.config(text=translation)


root = tk.Tk()
root.title("Українсько-англійський перекладач")
root.geometry("630x400")
root.configure(bg="lightblue")

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)

label_prompt = tk.Label(
    root,
    text="Введіть українське слово:",
    font=("Arial", 14),
    bg="lightblue"
)
label_prompt.grid(row=0, column=0, padx=20, pady=40, sticky="e")

entry_word = tk.Entry(root, font=("Arial", 14), width=20)
entry_word.grid(row=0, column=1, padx=20, pady=40, sticky="w")

btn_translate = tk.Button(
    root,
    text="Перекласти",
    font=("Arial", 13, "bold"),
    command=translate_word
)
btn_translate.grid(row=1, column=0, columnspan=2, pady=15)

label_res_title = tk.Label(
    root,
    text="Переклад англійською:",
    font=("Arial", 14),
    bg="lightblue"
)
label_res_title.grid(row=2, column=0, padx=20, pady=30, sticky="e")

label_result = tk.Label(
    root,
    text="---",
    font=("Arial", 14, "bold"),
    fg="darkblue",
    bg="lightblue"
)
label_result.grid(row=2, column=1, padx=20, pady=30, sticky="w")

root.mainloop()
