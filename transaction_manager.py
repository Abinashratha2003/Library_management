import json
import os
from datetime import datetime, timedelta
from book_manager import load_books, save_books

TRANS_FILE = "data/transactions.json"

def load_transactions():
    if not os.path.exists(TRANS_FILE):
        return []
    with open(TRANS_FILE, "r") as f:
        return json.load(f)

def save_transactions(transactions):
    with open(TRANS_FILE, "w") as f:
        json.dump(transactions, f, indent=4)

def issue_book(book_id, user_id):
    books = load_books()
    transactions = load_transactions()

    for b in books:
        if b["id"] == book_id and b["available"]:
            b["available"] = False

            due_date = datetime.now() + timedelta(days=7)

            transactions.append({
                "book_id": book_id,
                "user_id": user_id,
                "issue_date": str(datetime.now()),
                "due_date": str(due_date),
                "returned": False
            })

            save_books(books)
            save_transactions(transactions)

            print("✅ Book issued successfully!")
            return

    print("❌ Book not available")

def return_book(book_id):
    books = load_books()
    transactions = load_transactions()

    for t in transactions:
        if t["book_id"] == book_id and not t["returned"]:
            t["returned"] = True

            return_date = datetime.now()
            due_date = datetime.fromisoformat(t["due_date"])

            fine = 0
            if return_date > due_date:
                fine = (return_date - due_date).days * 5

            for b in books:
                if b["id"] == book_id:
                    b["available"] = True

            save_books(books)
            save_transactions(transactions)

            print(f"✅ Book returned. Fine: ₹{fine}")
            return

    print("❌ No record found")