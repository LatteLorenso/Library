from book import Book
from book_catalog import BookCatalog

book1 = Book("Война и Мир", "Лев Толстой", "978-5-17-000001")
book2 = Book("НИ СЫ", "Джен Синсеро", "879-5-15-000002")

catalog = BookCatalog()
catalog.add(book1)
catalog.add(book2)

print("Список всех книг:")
for item in catalog.books:
    print(item.title)

print("")

# print("Удаление:")
# catalog.remove("879-5-15-000002")
# catalog.remove("978-5-17-000001")

# for item in catalog.books:
#     print(item.title)

print("")

print("Поиск:")
catalog.search_isbn("978-5-17-000000")
catalog.search_title("НИ Сы")