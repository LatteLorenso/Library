"""Пример использования системы библиотеки.

Запуск: python main.py

ПОЧЕМУ ЭТО СООТВЕТСТВУЕТ SRP (принцип единственной ответственности):

  Book            -> только данные книги
  BookCatalog     -> только добавление/удаление/поиск
  JsonBookStorage -> только сохранение и загрузка
  Notifier        -> только отправка уведомлений
  ActionLogger    -> только журнал действий
  LibraryService  -> только оркестрация (порядок вызовов)

У каждого класса ровно одна причина для изменения:
  - сменился формат хранения (JSON -> БД)  -> меняем только BookStorage;
  - нужен email вместо консоли             -> добавляем новый Notifier;
  - нужен лог в формате JSON/в облако      -> меняем только ActionLogger;
  - появились новые правила поиска         -> меняем только BookCatalog.

КАК ЭТО ПОМОГАЕТ ПОДДЕРЖКЕ И РАСШИРЕНИЮ:
  - изменения локальны и не ломают соседние части системы;
  - каждый класс можно тестировать отдельно (подставляя заглушки);
  - код читается проще: по названию класса ясно, что он делает;
  - в «божественном» классе Library, который делает всё сразу, любая
    правка рисковала бы затронуть чужую логику.
"""
from book import Book
from book_catalog import BookCatalog
from book_storage import JsonBookStorage
from notifier import ConsoleNotifier
from action_logger import ActionLogger
from library_service import LibraryService


def main() -> None:
    storage = JsonBookStorage("books.json")
    catalog = BookCatalog(storage.load())  # подгружаем сохранённые книги
    notifier = ConsoleNotifier()
    logger = ActionLogger("library.log")

    library = LibraryService(catalog, storage, notifier, logger)

    # 1-4. Добавление книги + сохранение + уведомление + лог
    library.add_book(
        Book(isbn="978-5-17-000001", title="Чистая архитектура", author="Роберт Мартин"),
        added_by="admin",
        subscribers=["alice", "bob"],
    )

    # Поиск
    print("Найдено:", library.search_books("архитектура"))

    # Уведомление о просрочке
    library.notify_overdue("alice", "Чистая архитектура")

    # Удаление
    library.remove_book("978-5-17-000001", removed_by="admin")


if __name__ == "__main__":
    main()
