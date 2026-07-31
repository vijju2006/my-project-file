class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        self.books.append(Book(book_id, title, author))
        print("Book Added Successfully!")

    def add_member(self):
        member_id = input("Enter Member ID: ")
        name = input("Enter Member Name: ")
        self.members.append(Member(member_id, name))
        print("Member Added Successfully!")

    def search_book(self):
        title = input("Enter Book Title: ")
        for book in self.books:
            if book.title.lower() == title.lower():
                print("Book Found")
                print("ID:", book.book_id)
                print("Title:", book.title)
                print("Author:", book.author)
                print("Available:", "Yes" if book.available else "No")
                return
        print("Book Not Found!")

    def borrow_book(self):
        book_id = input("Enter Book ID: ")
        for book in self.books:
            if book.book_id == book_id:
                if book.available:
                    book.available = False
                    print("Book Borrowed Successfully!")
                else:
                    print("Book Already Borrowed!")
                return
        print("Book Not Found!")

    def return_book(self):
        book_id = input("Enter Book ID: ")
        for book in self.books:
            if book.book_id == book_id:
                if not book.available:
                    book.available = True
                    print("Book Returned Successfully!")
                else:
                    print("Book Was Not Borrowed!")
                return
        print("Book Not Found!")

    def display_books(self):
        if len(self.books) == 0:
            print("No Books Available")
            return
        print("\nLibrary Books")
        print("-" * 50)
        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(book.book_id, "|", book.title, "|", book.author, "|", status)


library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Display Books")
    print("7. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        library.add_book()
    elif choice == 2:
        library.add_member()
    elif choice == 3:
        library.search_book()
    elif choice == 4:
        library.borrow_book()
    elif choice == 5:
        library.return_book()
    elif choice == 6:
        library.display_books()
    elif choice == 7:
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")