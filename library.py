books = []

def add_book(book_name):
    books.append(book_name)
    print(f"Book '{book_name}' added successfully")

def view_books():
    if not books:
        print("No books available")
    else:
        print("Available books:")
        for book in books:
            print("-", book)

def main():
    while True:
        print("\n1. Add Book")
        print("2. View Books")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter book name: ")
            add_book(name)
        elif choice == "2":
            view_books()
        elif choice == "3":
            print("Exiting Library System")
            break
        else:
            print("Invalid choice")

main()