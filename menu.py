books = []


def show_menu():
    print("\n============MY BOOK MANAGER=============")
    print("1. view books")
    print("2. add book")
    print("3. Exit")


def view_books():
    book_number = 1
    if not books:
        print("\nThe library is empty\n")

    else:
        print("List of books:")
        for book in books:
            print(f"{book_number}.  {book}")
            book_number+=1
def add_book():
    title = input("Enter book title: ")
    record = {"title": title, "read": True}
    books.append(record)
    print(f"{title} added successfully!!")

while True:
    show_menu()
    choice = input("Choose from 1-3\n >>>>")

    if choice == "1":
        view_books()

    elif choice == "2":
        add_book()

    elif choice == "3":
        print("goodbye!!! ")
        break
    else:
        print("Invalid input, choose 1, 2 or 3")
