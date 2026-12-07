from bookClass import Book

b = Book(0,"",0,"")

while True:
    print("\n1. Add Book")
    print("2. Delete Book")
    print("3. Display Books")
    print("4. Search Book")
    print("5. Exit")

    ch = int(input("Enter Choice: "))

    if ch == 1:
        b.add()
    elif ch == 2:
        b.delete()
    elif ch == 3:
        b.display()
    elif ch == 4:
        b.search()
    elif ch == 5:
        break
    else:
        print("Invalid Choice!")
