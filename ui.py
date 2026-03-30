import tkinter as tk
from tkinter import messagebox
import json
from book_manager import add_book
from transaction_manager import issue_book, return_book

root = tk.Tk()
root.title("Library Management System")
root.geometry("500x500")

# ===== CLEAR SCREEN =====
def clear():
    for widget in root.winfo_children():
        widget.destroy()

# ===== LOGIN PAGE =====
def login_page():
    clear()

    tk.Label(root, text="Library Management System", font=("Arial", 16)).pack(pady=20)

    tk.Button(root, text="Admin Login", width=20, command=admin_login).pack(pady=10)
    tk.Button(root, text="User Login", width=20, command=user_login).pack(pady=10)

# ===== ADMIN LOGIN =====
def admin_login():
    clear()

    tk.Label(root, text="Admin Login", font=("Arial", 14)).pack(pady=10)

    tk.Label(root, text="Username").pack()
    user = tk.Entry(root)
    user.pack()

    tk.Label(root, text="Password").pack()
    pwd = tk.Entry(root, show="*")
    pwd.pack()

    def check():
        if user.get() == "admin" and pwd.get() == "1234":
            admin_home()
        else:
            messagebox.showerror("Error", "Invalid Login")

    tk.Button(root, text="Login", command=check).pack(pady=5)
    tk.Button(root, text="Back", command=login_page).pack()

# ===== USER LOGIN =====
def user_login():
    clear()

    tk.Label(root, text="User Login", font=("Arial", 14)).pack(pady=10)

    tk.Label(root, text="Enter User ID").pack()
    uid = tk.Entry(root)
    uid.pack()

    def check():
        try:
            user_id = int(uid.get())
            with open("data/users.json") as f:
                users = json.load(f)

            for u in users:
                if u["id"] == user_id:
                    user_home(user_id)
                    return

            messagebox.showerror("Error", "User not found")
        except:
            messagebox.showerror("Error", "Invalid Input")

    tk.Button(root, text="Login", command=check).pack(pady=5)
    tk.Button(root, text="Back", command=login_page).pack()

# ===== ADMIN HOME =====
def admin_home():
    clear()

    tk.Label(root, text="Admin Home Page", font=("Arial", 16)).pack(pady=10)

    # MENU
    tk.Button(root, text="Maintenance", width=20, command=maintenance_page).pack(pady=5)
    tk.Button(root, text="Reports", width=20, command=reports_page).pack(pady=5)
    tk.Button(root, text="Transactions", width=20, command=lambda: transactions_page("admin")).pack(pady=5)

    # PRODUCT DETAILS (SHIFTED HERE)
    tk.Label(root, text="\nProduct Details", font=("Arial", 14)).pack()

    tk.Label(root, text="Code From   Code To   Category").pack()

    data = [
        ("SC0001", "SC0004", "Science"),
        ("EC0001", "EC0004", "Economics"),
        ("FC0001", "FC0004", "Fiction"),
        ("CH0001", "CH0004", "Children"),
        ("PD0001", "PD0004", "Personal Dev")
    ]

    for d in data:
        tk.Label(root, text=f"{d[0]}   {d[1]}   {d[2]}").pack()

    tk.Button(root, text="Log Out", command=login_page).pack(pady=20)
#==add book fun==
def add_book_ui():
    clear()

    tk.Label(root, text="Add Book").pack()

    tk.Label(root, text="Enter Title").pack()
    title = tk.Entry(root)
    title.pack()

    tk.Label(root, text="Enter Author").pack()
    author = tk.Entry(root)
    author.pack()

    def save():
        try:
            add_book(title.get(), author.get())
            messagebox.showinfo("Success", "Book Added")
        except:
            messagebox.showerror("Error", "Failed to add book")

    tk.Button(root, text="Save", command=save).pack()
    tk.Button(root, text="Back", command=maintenance_page).pack()

# ===== MAINTENANCE =====
def maintenance_page():
    clear()

    tk.Label(root, text="Maintenance Page", font=("Arial", 16)).pack(pady=10)

    # ===== ACTIONS ONLY =====
    tk.Button(root, text="Add Book", width=20, command=add_book_ui).pack(pady=5)
    tk.Button(root, text="Update Book", width=20, command=update_book_ui).pack(pady=5)

    tk.Button(root, text="Add User", width=20, command=add_user_ui).pack(pady=5)
    tk.Button(root, text="Update User", width=20, command=update_user_ui).pack(pady=5)

    tk.Button(root, text="Add Membership", width=20, command=add_membership_ui).pack(pady=5)
    tk.Button(root, text="Update Membership", width=20, command=update_membership_ui).pack(pady=5)

    tk.Button(root, text="Back", command=admin_home).pack(pady=15)
# ===== REPORTS =====
def reports_page():
    clear()
    tk.Label(root, text="Reports Page (Demo)", font=("Arial", 14)).pack(pady=20)
    tk.Button(root, text="Back", command=admin_home).pack()

# ===== TRANSACTIONS =====
def transactions_page(role, user_id=None):
    clear()

    tk.Label(root, text="Transactions", font=("Arial", 16)).pack(pady=10)

    tk.Button(root, text="Check Book Availability", width=25,
              command=lambda: check_book_ui()).pack(pady=5)

    tk.Button(root, text="Issue Book", width=25,
              command=lambda: issue_book_ui()).pack(pady=5)

    tk.Button(root, text="Return Book", width=25,
              command=lambda: return_book_ui()).pack(pady=5)

    tk.Button(root, text="Pay Fine", width=25,
              command=lambda: pay_fine_ui()).pack(pady=5)

    if role == "admin":
        tk.Button(root, text="Home", command=admin_home).pack(pady=5)
    else:
        tk.Button(root, text="Back", command=lambda: user_home(user_id)).pack(pady=5)
    tk.Button(root, text="Log Out", command=login_page).pack(pady=5)
#===Check Book Availability===
def check_book_ui():
    clear()

    tk.Label(root, text="Check Book Availability").pack()

    # ✅ ADD THESE INPUTS
    tk.Label(root, text="Enter Book Title").pack()
    title = tk.Entry(root)
    title.pack()

    tk.Label(root, text="Enter Author Name").pack()
    author = tk.Entry(root)
    author.pack()

    def check():
        try:
            with open("data/books.json") as f:
                books = json.load(f)

            for b in books:
                if b["title"].lower() == title.get().lower() and b["author"].lower() == author.get().lower():
                    status = "Available" if b["available"] else "Issued"
                    messagebox.showinfo("Status", status)
                    return

            messagebox.showerror("Error", "Book not found")

        except:
            messagebox.showerror("Error", "Invalid Input")

    tk.Button(root, text="Check", command=check).pack()
    tk.Button(root, text="Back", command=lambda: transactions_page("admin")).pack(pady=5)
#==Issue Book (Admin side)==
def issue_book_ui():
    clear()

    tk.Label(root, text="Book Issue", font=("Arial", 16)).pack(pady=10)

    # ===== BOOK NAME (Dropdown) =====
    tk.Label(root, text="Enter Book Name").pack()

    book_var = tk.StringVar()
    books_list = []

    try:
        with open("data/books.json") as f:
            books = json.load(f)
            books_list = [b["title"] for b in books]
    except:
        books_list = []

    if not books_list:
        books_list = ["No Books Available"]

    book_menu = tk.OptionMenu(root, book_var, *books_list)
    book_menu.pack()

    # ===== AUTHOR =====
    tk.Label(root, text="Enter Author").pack()
    author = tk.Entry(root)
    author.pack()

    # ===== ISSUE DATE =====
    tk.Label(root, text="Issue Date (DD-MM-YYYY)").pack()
    issue_date = tk.Entry(root)
    issue_date.pack()

    # ===== RETURN DATE =====
    tk.Label(root, text="Return Date (DD-MM-YYYY)").pack()
    return_date = tk.Entry(root)
    return_date.pack()

    # ===== REMARKS =====
    tk.Label(root, text="Remarks (Optional)").pack()
    remarks = tk.Text(root, height=3, width=30)
    remarks.pack()

    # ===== ISSUE FUNCTION =====
    def issue():
        try:
            selected_title = book_var.get()

            with open("data/books.json") as f:
                books = json.load(f)

            for b in books:
                if b["title"] == selected_title and b["author"].lower() == author.get().lower():
                    if b["available"]:
                        issue_book(b["id"], 1)  # default user id = 1
                        messagebox.showinfo("Success", "Book Issued")
                        return
                    else:
                        messagebox.showerror("Error", "Book already issued")
                        return

            messagebox.showerror("Error", "Book not found")

        except:
            messagebox.showerror("Error", "Invalid Input")

    # ===== BUTTONS =====
    tk.Button(root, text="Issue Book", command=issue).pack(pady=5)
    tk.Button(root, text="Back", command=transactions_page).pack(pady=5)
    tk.Button(root, text="Log Out", command=login_page).pack(pady=5)
#==Return Book==
def return_book_ui():
    clear()

    tk.Label(root, text="Return Book").pack()

    book = tk.Entry(root)
    book.pack()

    def ret():
        try:
            return_book(int(book.get()))
            messagebox.showinfo("Success", "Book Returned")
        except:
            messagebox.showerror("Error", "Invalid input")

    tk.Button(root, text="Return", command=ret).pack()
    tk.Button(root, text="Back", command=lambda: transactions_page("admin")).pack()
#==Pay Fine==
def pay_fine_ui():
    clear()

    tk.Label(root, text="Pay Fine").pack()

    tk.Label(root, text="Enter Amount").pack()
    amt = tk.Entry(root)
    amt.pack()

    def pay():
        messagebox.showinfo("Success", f"Fine of ₹{amt.get()} paid")

    tk.Button(root, text="Pay", command=pay).pack()
    tk.Button(root, text="Back", command=lambda: transactions_page("admin")).pack()
# ===== USER HOME =====
def user_home(user_id):
    clear()

    tk.Label(root, text=f"User Home Page (ID: {user_id})", font=("Arial", 16)).pack(pady=10)

    # SAME AS ADMIN (except Maintenance removed)
    tk.Button(root, text="Reports", width=20, command=reports_page).pack(pady=5)
    tk.Button(root, text="Transactions", width=20, command=lambda: transactions_page("user", user_id)).pack(pady=5)

    # PRODUCT DETAILS (same as admin)
    tk.Label(root, text="\nProduct Details", font=("Arial", 14)).pack()

    tk.Label(root, text="Code From   Code To   Category").pack()

    data = [
        ("SC0001", "SC0004", "Science"),
        ("EC0001", "EC0004", "Economics"),
        ("FC0001", "FC0004", "Fiction"),
        ("CH0001", "CH0004", "Children"),
        ("PD0001", "PD0004", "Personal Dev")
    ]

    for d in data:
        tk.Label(root, text=f"{d[0]}   {d[1]}   {d[2]}").pack()

    tk.Button(root, text="Log Out", command=login_page).pack(pady=20)
#==user transaction==
# def user_transactions_page(user_id):
#     clear()

#     tk.Label(root, text="User Transactions", font=("Arial", 16)).pack(pady=10)

#     # ===== BOOK NAME (Dropdown) =====
#     tk.Label(root, text="Enter Book Name").pack()

#     book_var = tk.StringVar()
#     books_list = []

#     try:
#         with open("data/books.json") as f:
#             books = json.load(f)
#             books_list = [b["title"] for b in books]
#     except:
#         books_list = []

#     if not books_list:
#         books_list = ["No Books Available"]

#     book_menu = tk.OptionMenu(root, book_var, *books_list)
#     book_menu.pack()

#     # ===== AUTHOR =====
#     tk.Label(root, text="Enter Author").pack()
#     author = tk.Entry(root)
#     author.pack()

#     # ===== ISSUE DATE =====
#     tk.Label(root, text="Issue Date (DD-MM-YYYY)").pack()
#     issue_date = tk.Entry(root)
#     issue_date.pack()

#     # ===== RETURN DATE =====
#     tk.Label(root, text="Return Date (DD-MM-YYYY)").pack()
#     return_date = tk.Entry(root)
#     return_date.pack()

#     # ===== REMARKS =====
#     tk.Label(root, text="Remarks (Optional)").pack()
#     remarks = tk.Text(root, height=3, width=30)
#     remarks.pack()

#     # ===== FUNCTIONS =====
#     def check():
#         try:
#             with open("data/books.json") as f:
#                 books = json.load(f)

#             for b in books:
#                 if b["title"] == book_var.get() and b["author"].lower() == author.get().lower():
#                     status = "Available" if b["available"] else "Issued"
#                     messagebox.showinfo("Status", status)
#                     return

#             messagebox.showerror("Error", "Book not found")
#         except:
#             messagebox.showerror("Error", "Error checking")

#     def issue():
#         try:
#             with open("data/books.json") as f:
#                 books = json.load(f)

#             for b in books:
#                 if b["title"] == book_var.get():
#                     issue_book(b["id"], user_id)
#                     messagebox.showinfo("Success", "Book Issued")
#                     return
#         except:
#             messagebox.showerror("Error", "Invalid Input")

#     def ret():
#         try:
#             with open("data/books.json") as f:
#                 books = json.load(f)
#             for b in books:
#                 if b["title"] == book_var.get():
#                     return_book(b["id"])
#                     messagebox.showinfo("Success", "Book Returned")
#                     return
#         except:
#             messagebox.showerror("Error", "Invalid Input")

#     def pay():
#         messagebox.showinfo("Success", "Fine Paid")

#     # ===== BUTTONS =====
#     tk.Button(root, text="Check Availability", command=check).pack(pady=5)
#     tk.Button(root, text="Issue Book", command=issue).pack(pady=5)
#     tk.Button(root, text="Return Book", command=ret).pack(pady=5)
#     tk.Button(root, text="Pay Fine", command=pay).pack(pady=5)

#     tk.Button(root, text="Back", command=lambda: user_home(user_id)).pack(pady=10)
#     tk.Button(root, text="Log Out", command=login_page).pack(pady=5)

# ===== VIEW BOOKS =====
def view_books():
    with open("data/books.json") as f:
        books = json.load(f)

    text = ""
    for b in books:
        status = "Available" if b["available"] else "Issued"
        text += f"{b['id']} - {b['title']} ({status})\n"

    messagebox.showinfo("Books", text if text else "No Books Available")
#==== update book====
def update_book_ui():
    clear()

    tk.Label(root, text="Update Book").pack()

    id_entry = tk.Entry(root)
    id_entry.pack()

    title_entry = tk.Entry(root)
    title_entry.pack()

    def update():
        import json
        with open("data/books.json") as f:
            books = json.load(f)

        for b in books:
            if b["id"] == int(id_entry.get()):
                b["title"] = title_entry.get()

        with open("data/books.json", "w") as f:
            json.dump(books, f, indent=4)

        messagebox.showinfo("Success", "Book Updated")

    tk.Button(root, text="Update", command=update).pack()
    tk.Button(root, text="Back", command=maintenance_page).pack()
#===add user====
def add_user_ui():
    clear()

    tk.Label(root, text="Add User").pack()

    name = tk.Entry(root)
    name.pack()

    def save():
        import json
        with open("data/users.json") as f:
            users = json.load(f)

        users.append({
            "id": len(users)+1,
            "name": name.get()
        })

        with open("data/users.json", "w") as f:
            json.dump(users, f, indent=4)

        messagebox.showinfo("Success", "User Added")

    tk.Button(root, text="Save", command=save).pack()
    tk.Button(root, text="Back", command=maintenance_page).pack()
#===updsate user===
def update_user_ui():
    clear()

    tk.Label(root, text="Update User").pack()

    id_entry = tk.Entry(root)
    id_entry.pack()

    name_entry = tk.Entry(root)
    name_entry.pack()

    def update():
        import json
        with open("data/users.json") as f:
            users = json.load(f)

        for u in users:
            if u["id"] == int(id_entry.get()):
                u["name"] = name_entry.get()

        with open("data/users.json", "w") as f:
            json.dump(users, f, indent=4)

        messagebox.showinfo("Success", "User Updated")

    tk.Button(root, text="Update", command=update).pack()
    tk.Button(root, text="Back", command=maintenance_page).pack()
#==add membership==
def add_membership_ui():
    clear()

    tk.Label(root, text="Add Membership").pack()

    name = tk.Entry(root)
    name.pack()

    def save():
        import json
        with open("data/membership.json") as f:
            data = json.load(f)

        data.append({"type": name.get()})

        with open("data/membership.json", "w") as f:
            json.dump(data, f, indent=4)

        messagebox.showinfo("Success", "Membership Added")

    tk.Button(root, text="Save", command=save).pack()
    tk.Button(root, text="Back", command=maintenance_page).pack()
#====update membership===
def update_membership_ui():
    clear()

    tk.Label(root, text="Update Membership").pack()

    old = tk.Entry(root)
    old.pack()

    new = tk.Entry(root)
    new.pack()

    def update():
        import json
        with open("data/membership.json") as f:
            data = json.load(f)

        for m in data:
            if m["type"] == old.get():
                m["type"] = new.get()

        with open("data/membership.json", "w") as f:
            json.dump(data, f, indent=4)

        messagebox.showinfo("Success", "Updated")

    tk.Button(root, text="Update", command=update).pack()
    tk.Button(root, text="Back", command=maintenance_page).pack()

# ===== START =====
login_page()
root.mainloop()