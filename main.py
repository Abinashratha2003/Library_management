from book_manager import add_book, view_books, search_book
from user_manager import register_user
from transaction_manager import issue_book, return_book

def admin_menu():
    while True:
        print("\n--- Admin Menu ---")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Enter title: ")
            author = input("Enter author: ")
            add_book(title, author)

        elif choice == "2":
            view_books()

        elif choice == "3":
            keyword = input("Enter keyword: ")
            search_book(keyword)

        elif choice == "4":
            break

        else:
            print("Invalid choice")


def user_menu():
    user_id = int(input("Enter your user ID: "))

    while True:
        print("\n--- User Menu ---")
        print("1. View Books")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            view_books()

        elif choice == "2":
            book_id = int(input("Enter book ID: "))
            issue_book(book_id, user_id)

        elif choice == "3":
            book_id = int(input("Enter book ID: "))
            return_book(book_id)

        elif choice == "4":
            break

        else:
            print("Invalid choice")


def main():
    while True:
        print("\n=== Library System ===")
        print("1. Admin")
        print("2. User")
        print("3. Register User")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            admin_menu()
        elif choice == "2":
            user_menu()
        elif choice == "3":
            name = input("Enter your name: ")
            register_user(name)
        elif choice == "4":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()