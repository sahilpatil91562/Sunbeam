class Author:
    def __init__(self, name):
        self.name = name

class Book:
    def __init__(self, book_name, author):
        self.book_name = book_name
        self.author = author

    def display(self):
        print("Book Name:", self.book_name)
        print("Author Name:", self.author.name)

a1 = Author("Sane guruji")
b1 = Book("Shamchi aai", a1)
b1.display()