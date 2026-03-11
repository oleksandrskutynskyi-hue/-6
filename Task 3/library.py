class Book:
    def __init__(self, name, author, count):
        self.name = name
        self.author = author
        self.count = count

    def __str__(self):
        return f"Книга: '{self.name}' | Автор: {self.author} | Кількість: {self.count}"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, name, author, count):

        for book in self.books:
            if book.name == name and book.author == author:
                book.count += count
                return

        new_book = Book(name, author, count)
        self.books.append(new_book)

    def user_take_book(self, name, author):
        for book in self.books:
            if book.name == name and book.author == author:
                if book.count > 0:
                    book.count -= 1
                    print(f"Ви взяли книгу: {name}")
                else:
                    print(f"На жаль, книги '{name}' зараз немає в наявності.")
                return
        print(f"Книги '{name}' від {author} не існує в бібліотеці.")

    def show_books(self):
        print("\n--- Список книг у бібліотеці ---")
        for book in self.books:
            print(book)


my_lib = Library()
my_lib.add_book("Кобзар", "Т. Шевченко", 5)
my_lib.add_book("Кобзар", "Т. Шевченко", 2) # Додасть кількість
my_lib.add_book("1984", "Дж. Орвелл", 1)

my_lib.show_books()
my_lib.user_take_book("1984", "Дж. Орвелл")
my_lib.user_take_book("1984", "Дж. Орвелл") # Перевірка на відсутність
my_lib.show_books()
