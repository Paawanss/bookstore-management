import hashlib
import os
import sqlite3

# The whole database is one file, created automatically.
db = sqlite3.connect("store.db")
db.execute("CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, salt BLOB, password_hash BLOB)")


def hash_password(password, salt):
    # Turns the password into bytes that can't simply be read back.
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)


def signup():
    username = input("Username: ").strip()
    password = input("Password: ")
    salt = os.urandom(16)
    try:
        with db:  # saves automatically
            db.execute("INSERT INTO users VALUES (?, ?, ?)",
                       (username, salt, hash_password(password, salt)))
        print("Signup successful")
    except sqlite3.IntegrityError:
        print("That username already exists")


def login():
    username = input("Username: ").strip()
    password = input("Password: ")
    # Fetch the password of THIS user only. The ? keeps input out of the SQL.
    row = db.execute("SELECT salt, password_hash FROM users WHERE username = ?",
                     (username,)).fetchone()
    if row and hash_password(password, row[0]) == row[1]:
        print("Login successful")
        return True
    print("Wrong username or password")
    return False

#Inside the database, we have two tables: books and sales. The books table has three columns: name, price, and quantity. The sales table has five columns: customer, phone, book, quantity, and total. The books table is used to store information about the books available in the store, while the sales table is used to record information about each sale made in the store.
db.execute("CREATE TABLE IF NOT EXISTS books (name TEXT PRIMARY KEY, price INTEGER, quantity INTEGER)")
db.execute("CREATE TABLE IF NOT EXISTS sales (customer TEXT, phone TEXT, book TEXT, quantity INTEGER, total INTEGER)")

# Add some books to the database if they don't already exist
with db:
    db.execute("INSERT OR IGNORE INTO books VALUES ('Atomic Habits', 500, 10)")
    db.execute("INSERT OR IGNORE INTO books VALUES ('Ikigai', 300, 2)")


def low_stock():
    rows = db.execute("SELECT name, quantity FROM books WHERE quantity < 5").fetchall()
    for name, quantity in rows:
        print(name, quantity)
low_stock()


def sell_book():
    customer = input("Customer name: ").strip()
    phone = input("Phone: ").strip()
    name = input("Book name: ").strip()
    qty = int(input("Quantity: "))
    if qty <= 0:
        print("Quantity must be at least 1")
        return
    with db:
        result = db.execute("UPDATE books SET quantity = quantity - ? WHERE name = ? COLLATE NOCASE AND quantity >= ?", (qty, name, qty))
        if result.rowcount == 0:
            print("Book not found or not enough stock")
            return
        price = db.execute("SELECT price FROM books WHERE name = ? COLLATE NOCASE", (name,)).fetchone()[0]
        db.execute("INSERT INTO sales (customer, phone, book, quantity, total) VALUES (?, ?, ?, ?, ?)", (customer, phone, name, qty, price * qty))
    print("Sold. Total: Rs", price * qty)


def add_book():
    name = input("Book name: ").strip()
    qty = int(input("Quantity: "))
    if not name or qty <= 0:
        print("Enter a name and a quantity above 0")
        return
    with db:
        result = db.execute("UPDATE books SET quantity = quantity + ? WHERE name = ? COLLATE NOCASE", (qty, name))
    if result.rowcount == 1:
        print("Stock updated")
        return
    price = int(input("Price: "))
    if price <= 0:
        print("Price must be above 0")
        return
    with db:
        db.execute("INSERT INTO books (name, price, quantity) VALUES (?, ?, ?)", (name, price, qty))
    print("New book added")


def view_books():
    rows = db.execute("SELECT name, price, quantity FROM books WHERE quantity > 0 ORDER BY name").fetchall()
    if not rows:
        print("No books available")
    for name, price, quantity in rows:
        print(f"{name} | Rs {price} | {quantity} in stock")


def total_income():
    total = db.execute("SELECT SUM(total) FROM sales").fetchone()[0]
    print("Total income: Rs", total or 0)


def search_book():
    word = input("Search: ").strip()
    rows = db.execute("SELECT name, price, quantity FROM books WHERE name LIKE ?", (f"%{word}%",)).fetchall()
    if not rows:
        print("No matching books")
    for name, price, quantity in rows:
        print(f"{name} | Rs {price} | {quantity} in stock")


def staff_menu():
    while True:
        choice = input("\n1. Low stock  2. Sell  3. Add book  4. View books  5. Total income  6. Search  7. Logout : ")
        if choice == "1":
            low_stock()
        elif choice == "2":
            sell_book()
        elif choice == "3":
            add_book()
        elif choice == "4":
            view_books()
        elif choice == "5":
            total_income()
        elif choice == "6":
            search_book()
        elif choice == "7":
            return
        else:
            print("Choose 1 to 7")


while True:
    choice = input("\n1. Signup  2. Login  3. Exit : ")
    if choice == "1":
        signup()
    elif choice == "2":
        if login():
            staff_menu()
    elif choice == "3":
        break
    else:
        print("Choose 1 to 3")