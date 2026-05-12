class Taggable:
    def tag(self):
        raise NotImplementedError()


class Book(Taggable):
    next_code = 1

    def __init__(self, author, title):
        if not title:
            raise ValueError("Название книги не может быть пустым")

        self.author = author
        self.title = title
        self.code = None

    def set_code(self):
        self.code = Book.next_code
        Book.next_code += 1

    def tag(self):
        words = self.title.split()
        return [word for word in words if word[0].isupper()]

    def __str__(self):
        parts = self.author.split()

        if len(parts) >= 2:
            first = parts[0][0]
            last = parts[1]
            author_str = f"{first}.{last}"
        else:
            author_str = self.author

        return f"[{self.code}] {author_str} '{self.title}'"


class Library:
    def __init__(self, number, address):
        self.number = number
        self.address = address
        self.books = []

    def __iadd__(self, book):
        book.set_code()
        self.books.append(book)
        return self

    def __iter__(self):
        return iter(self.books)


# Проверка
lib = Library(1, '51 Some str., NY')

lib += Book('Leo Tolstoi', 'War and Peace')
lib += Book('Charles Dickens', 'David Copperfield')

for book in lib:
    print(book)
    print(book.tag())
