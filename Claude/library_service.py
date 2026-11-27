"""LibraryService — сценарии использования (use cases) библиотеки.

Ответственность: ТОЛЬКО связывать готовые компоненты в нужной
последовательности (добавить -> сохранить -> залогировать -> уведомить).
Сам он ничего не умеет хранить, отправлять или записывать —
всё делегирует специализированным классам.
Зависимости передаются в конструктор, поэтому их легко подменять
(например, на заглушки в тестах).
"""
from book import Book
from book_catalog import BookCatalog
from book_storage import JsonBookStorage
from notifier import Notifier
from action_logger import ActionLogger


class LibraryService:
    def __init__(self, catalog: BookCatalog, storage: JsonBookStorage,
                 notifier: Notifier, logger: ActionLogger):
        self._catalog = catalog
        self._storage = storage
        self._notifier = notifier
        self._logger = logger

    def add_book(self, book: Book, added_by: str, subscribers: list[str]) -> None:
        """Добавляет книгу, сохраняет, пишет лог и уведомляет подписчиков."""
        self._catalog.add(book)
        self._storage.save(self._catalog.all())
        self._logger.log(added_by, f"добавил книгу '{book.title}' ({book.isbn})")
        for user in subscribers:
            self._notifier.send(user, f"В библиотеке новая книга: '{book.title}'")

    def remove_book(self, isbn: str, removed_by: str) -> None:
        """Удаляет книгу, сохраняет изменения и пишет лог."""
        book = self._catalog.remove(isbn)
        self._storage.save(self._catalog.all())
        self._logger.log(removed_by, f"удалил книгу '{book.title}' ({isbn})")

    def search_books(self, query: str) -> list[Book]:
        """Ищет книги в каталоге."""
        return self._catalog.search(query)

    def notify_overdue(self, user: str, book_title: str) -> None:
        """Уведомляет пользователя о просроченной книге."""
        self._notifier.send(user, f"Книга '{book_title}' просрочена, верните её")
        self._logger.log("system", f"отправлено уведомление о просрочке для {user}")
