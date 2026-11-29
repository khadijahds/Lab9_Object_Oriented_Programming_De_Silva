
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def borrow(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        if not self.available:
            self.available = True
            return True
        return False


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        book = Book(title, author)
        self.books.append(book)
        print(f"Book '{title}' added successfully.")

    def display_books(self):
        print("\n--- Library Books ---")

        if not self.books:
            print("No books in the library.")
            return

        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(f"Title: {book.title} | Author: {book.author} | Status: {status}")

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.borrow():
                    print(f"You successfully borrowed '{book.title}'.")
                else:
                    print("This book is already borrowed.")
                return

        print("Book not found.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.return_book():
                    print(f"You successfully returned '{book.title}'.")
                else:
                    print("This book is not currently borrowed.")
                return

        print("Book not found.")


library = Library()

while True:
    print("\n=== Library Book Management System ===")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter book title: ")
        author = input("Enter author: ")

        if title.strip() and author.strip():
            library.add_book(title, author)
        else:
            print("Title and author cannot be empty.")

    elif choice == "2":
        library.display_books()

    elif choice == "3":
        title = input("Enter book title to borrow: ")
        library.borrow_book(title)

    elif choice == "4":
        title = input("Enter book title to return: ")
        library.return_book(title)

    elif choice == "5":
        print("Exiting Library System.")
        break

    else:
        print("Invalid choice. Please try again.")
