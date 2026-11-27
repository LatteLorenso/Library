"""BookCatalog — управление коллекцией книг в памяти.

Ответственность: ТОЛЬКО добавлять, удалять и искать книги.
Он не сохраняет их на диск, не шлёт уведомления и не пишет логи.
"""
from book import Book


class BookCatalog:
    def __init__(self, books: list[Book] | None = None):
        self._books: dict[str, Book] = {b.isbn: b for b in (books or [])}

    def add(self, book: Book) -> None:
        """Добавляет книгу. Бросает ошибку, если ISBN уже есть."""
        if book.isbn in self._books:
            raise ValueError(f"Книга с ISBN {book.isbn} уже существует")
        self._books[book.isbn] = book

    def remove(self, isbn: str) -> Book:
        """Удаляет книгу по ISBN и возвращает её."""
        if isbn not in self._books:
            raise KeyError(f"Книга с ISBN {isbn} не найдена")
        return self._books.pop(isbn)

    def search(self, query: str) -> list[Book]:
        """Ищет книги по подстроке в названии или авторе."""
        q = query.lower()
        return [b for b in self._books.values()
                if q in b.title.lower() or q in b.author.lower()]

    def all(self) -> list[Book]:
        """Возвращает все книги."""
        return list(self._books.values())
