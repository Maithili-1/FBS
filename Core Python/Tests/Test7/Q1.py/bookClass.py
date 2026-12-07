
class Book:

    books = {}

    def __init__(self, bid, name, price, author):
        self.bid = bid
        self.name = name
        self.price = price
        self.author = author

    def add(self):
        bid = int(input("Enter Book ID: "))
        name = input("Enter Book Name: ")
        price = float(input("Enter Price: "))
        author = input("Enter Author: ")

        b = Book(bid, name, price, author)
        Book.books[bid] = b
        print("Book Added Successfully.")

    def delete(self):
        bid = int(input("Enter Book ID: "))

        if bid in Book.books:
            del Book.books[bid]
            print("Book Deleted Successfully.")
        else:
            print("Book Not Found.")

    def display(self):
        for b in Book.books.values():
            print(b.bid, b.name, b.price, b.author)

    def search(self):
        bid = int(input("Enter Book ID: "))

        if bid in Book.books:
            b = Book.books[bid]
            print(b.bid, b.name, b.price, b.author)
        else:
            print("Book Not Found.")
