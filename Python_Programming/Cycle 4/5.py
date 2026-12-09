class Publisher:
    def __init__(self, name):
        self.name = name
    def display(self):
        print("Publisher Name:", self.name)
class Book(Publisher):
    def __init__(self, name, title, author):
        super().__init__(name)
        self.title = title
        self.author = author
    def display(self):
        super().display()
        print("Book Title:", self.title)
        print("Author:", self.author)
class Python(Book):
    def __init__(self, name, title, author, price, no_of_pages):
        super().__init__(name, title, author)
        self.price = price
        self.no_of_pages = no_of_pages
    def display(self):
        super().display()
        print("Price:", self.price)
        print("Number of Pages:", self.no_of_pages)
name = input("Enter Publisher Name: ")
title = input("Enter Book Title: ")
author = input("Enter Author Name: ")
price = float(input("Enter Book Price: "))
no_of_pages = int(input("Enter Number of Pages: "))
p = Python(name, title, author, price, no_of_pages)
print("\nPython Book Details")
p.display()
