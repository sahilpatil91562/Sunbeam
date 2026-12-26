class Book():
    def __init__(self,title,author):
        self.title=title
        self.author=author

    def print_details(self):
        print(f"Title:{self.title}")
        print(f"Author:{self.author}")

b1=Book("Chhawa","Shivaji Sawant")
b1.print_details()