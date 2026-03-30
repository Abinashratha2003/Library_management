import json
import os

BOOK_FILE = "data/books.json"

def load_books():
    if not os.path.exists(BOOK_FILE):
        return []
    with open(BOOK_FILE, "r") as f:
        return json.load(f)

def save_books(books):
    with open(BOOK_FILE, "w") as f:
        json.dump(books, f, indent=4)

def add_book(title, author):
    books = load_books()
    book = {
        "id": len(books) + 1,
        "title": title,
        "author": author,
        "available": True
    }
    books.append(book)
    save_books(books)
    print("✅ Book added successfully!")

def view_books():
    books = load_books()
    if not books:
        print("No books available")
        return

    for b in books:
        status = "Available" if b["available"] else "Issued"
        print(f'{b["id"]}. {b["title"]} by {b["author"]} - {status}')

def search_book(keyword):
    books = load_books()
    results = [b for b in books if keyword.lower() in b["title"].lower()]

    if not results:
        print("No books found")
    else:
        for b in results:
            print(f'{b["id"]}. {b["title"]}')