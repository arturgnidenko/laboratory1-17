import random

class BOOKSHELF:
    def __init__(self, name, books=None):
        self.name = name
        self.books = [] if books is None else list(books)

    def add_book(self, book_title):
        self.books.append(book_title)
        print(f"Книгу '{book_title}' додано на полицю '{self.name}'.")

    def remove_book(self, book_title):
        if book_title in self.books:
            self.books.remove(book_title)
            print(f"Книгу '{book_title}' видалено з полиці '{self.name}'.")
        else:
            print(f"Книги '{book_title}' не знайдено на полиці.")

    def shuffle_books(self):
        random.shuffle(self.books)
        print(f"Книги на полиці '{self.name}' перемішано.")

    def show_books(self):
        print(f"Полиця '{self.name}': {self.books}")

shelf_name = input("Введіть назву полиці: ")
shelf = BOOKSHELF(shelf_name, ["Кобзар", "Гаррі Поттер", "1984"])

while True:
    print("\n1 - Показати полицю | 2 - Додати книгу | 3 - Видалити книгу | 4 - Перемішати | 0 - Вихід")
    choice = input("Оберіть дію: ")

    if choice == "1":
        shelf.show_books()
    elif choice == "2":
        title = input("Введіть назву нової книги: ")
        shelf.add_book(title)
    elif choice == "3":
        title = input("Введіть назву книги для видалення: ")
        shelf.remove_book(title)
    elif choice == "4":
        shelf.shuffle_books()
    elif choice == "0":
        print("Роботу завершено.")
        break
    else:
        print("Невірний вибір, спробуйте ще раз.")
