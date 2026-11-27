class BookCatalog:

    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def remove(self, isbn):
        for item in self.books:
            if item.isbn == isbn:
                self.books.remove(item)
                return

    def search_isbn(self, isbn):
        for item in self.books:
            if isbn == item.isbn:
                print(item.title)
                break
        else:
            print("Такой книги нет.")

    def search_title(self, title):
        for item in self.books:
            if title.lower() in item.title.lower():
                print(item.title)
                break
        else:
            print("Такой книги нет.")