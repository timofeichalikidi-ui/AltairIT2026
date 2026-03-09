import json
import os

class Book:
    def __init__(self, title, author, genre, year, description, status="не прочитана", favorite=False):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.description = description
        self.status = status
        self.favorite = favorite

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "year": self.year,
            "description": self.description,
            "status": self.status,
            "favorite": self.favorite
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["title"],
            data["author"],
            data["genre"],
            data["year"],
            data["description"],
            data["status"],
            data["favorite"]
        )

class TLibrary:
    def __init__(self, filename="books.json"):
        self.filename = filename
        self.books = []
        self.load_books()

    def add_book(self, title, author, genre, year, description):
        book = Book(title, author, genre, year, description)
        self.books.append(book)
        self.save_books()
        print(f"Книга '{title}' добавлена в библиотеку.")

    def view_books(self, sort_by=None, filter_genre=None, filter_status=None):
        books_to_show = self.books

        if filter_genre:
            books_to_show = [book for book in books_to_show if book.genre.lower() == filter_genre.lower()]

        if filter_status:
            books_to_show = [book for book in books_to_show if book.status.lower() == filter_status.lower()]

        if sort_by:
            if sort_by == "название":
                books_to_show.sort(key=lambda x: x.title)
            elif sort_by == "автор":
                books_to_show.sort(key=lambda x: x.author)
            elif sort_by == "год":
                books_to_show.sort(key=lambda x: x.year)

        if not books_to_show:
            print("Нет книг для отображения.")
            return

        for book in books_to_show:
            print(f"Название: {book.title}, Автор: {book.author}, Жанр: {book.genre}, Год: {book.year}, Статус: {book.status}")

    def add_to_favorites(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                book.favorite = True
                self.save_books()
                print(f"Книга '{title}' добавлена в избранное.")
                return
        print(f"Книга '{title}' не найдена.")

    def change_status(self, title, status):
        for book in self.books:
            if book.title.lower() == title.lower():
                book.status = status
                self.save_books()
                print(f"Статус книги '{title}' изменен на '{status}'.")
                return
        print(f"Книга '{title}' не найдена.")

    def remove_from_favorites(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                book.favorite = False
                self.save_books()
                print(f"Книга '{title}' удалена из избранного.")
                return
        print(f"Книга '{title}' не найдена.")

    def view_favorites(self):
        favorites = [book for book in self.books if book.favorite]
        if not favorites:
            print("В избранном нет книг.")
            return
        for book in favorites:
            print(f"Название: {book.title}, Автор: {book.author}, Жанр: {book.genre}")

    def delete_book(self, title):
        for i, book in enumerate(self.books):
            if book.title.lower() == title.lower():
                del self.books[i]
                self.save_books()
                print(f"Книга '{title}' удалена из библиотеки.")
                return
        print(f"Книга '{title}' не найдена.")

    def search_books(self, keyword):
        found_books = []
        for book in self.books:
            if (keyword.lower() in book.title.lower() or
                keyword.lower() in book.author.lower() or
                keyword.lower() in book.description.lower()):
                found_books.append(book)

        if not found_books:
            print("Книги не найдены.")
            return

        for book in found_books:
            print(f"Название: {book.title}, Автор: {book.author}, Жанр: {book.genre}")

    def save_books(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump([book.to_dict() for book in self.books], f, ensure_ascii=False, indent=4)

    def load_books(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                books_data = json.load(f)
                self.books = [Book.from_dict(data) for data in books_data]

def main():
    library = TLibrary()

    while True:
        print("\nМеню:")
        print("1. Добавить книгу")
        print("2. Просмотреть книги")
        print("3. Добавить книгу в избранное")
        print("4. Изменить статус книги")
        print("5. Удалить книгу из избранного")
        print("6. Просмотреть избранные книги")
        print("7. Удалить книгу из библиотеки")
        print("8. Поиск книги")
        print("9. Выйти")

        choice = input("Выберите действие: ")

        if choice == "1":
            title = input("Введите название книги: ")
            author = input("Введите автора книги: ")
            genre = input("Введите жанр книги: ")
            year = input("Введите год издания: ")
            description = input("Введите краткое описание: ")
            library.add_book(title, author, genre, year, description)

        elif choice == "2":
            sort_by = input("Сортировать по (название/автор/год/нет): ").lower()
            filter_genre = input("Фильтр по жанру (оставить пустым, если не нужно): ")
            filter_status = input("Фильтр по статусу (оставить пустым, если не нужно): ")
            library.view_books(
                sort_by if sort_by != "нет" else None,
                filter_genre if filter_genre else None,
                filter_status if filter_status else None
            )

        elif choice == "3":
            title = input("Введите название книги для добавления в избранное: ")
            library.add_to_favorites(title)

        elif choice == "4":
            title = input("Введите название книги: ")
            status = input("Введите новый статус (прочитана/не прочитана): ")
            library.change_status(title, status)

        elif choice == "5":
            title = input("Введите название книги для удаления из избранного: ")
            library.remove_from_favorites(title)

        elif choice == "6":
            library.view_favorites()

        elif choice == "7":
            title = input("Введите название книги для удаления из библиотеки: ")
            library.delete_book(title)

        elif choice == "8":
            keyword = input("Введите ключевое слово для поиска: ")
            library.search_books(keyword)

        elif choice == "9":
            print("Выход из программы.")
            break

        else:
            print("Некорректный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()
