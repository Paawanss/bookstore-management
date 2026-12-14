# Book Store Management System

A simple program to run a small book store from the terminal. Staff can log in, manage books, record sales and check the total income.

It is written in Python and uses SQLite to save data. It is a rebuild, with AI help, of a Class 12 project we made as a pair using MySQL.

## What you can do
| Option | What it does |
|---|---|
| Signup / Login | Create a staff account and sign in |
| Low stock | List books with fewer than 5 copies |
| Sell | Record a sale, reduce the stock and show the bill total |
| Add book | Add a new book, or add copies of an existing one |
| View books | See all books in stock with price and quantity |
| Total income | See the money earned from all sales |
| Search | Find a book by typing part of its name |

## How to run it
1. Install Python 3.
2. Download `bookstore.py`.
3. Open a terminal in the folder containing the file and run:

```bash
python3 bookstore.py
```

Nothing else needs to be installed. The first run creates the database file `store.db` and adds two sample books.

## How to use it
1. Choose `1` to sign up.
2. Choose `2` to log in.
3. Pick an option from the staff menu by typing its number.

## How the data is stored
| Table | Contains |
|---|---|
| `users` | Username and protected password |
| `books` | Book name, price and quantity |
| `sales` | Customer, phone, book, quantity and total |

## What I improved from the old version
- **Login:** it now checks the password of that particular user.
- **Passwords:** they are stored as salted hashes, not as readable text.
- **Safer queries:** typed text cannot change the database commands (SQL injection).
- **Selling:** an unknown book or low stock shows a message instead of crashing.
- **Prices:** the price is taken from the database, not typed at every sale.
- **Returning customers:** the same customer can buy more than once.

## Limitations
- Anyone can create a staff account.
- Typing letters where a number is expected stops the program.
- Passwords are visible while typing.
- Search works by book name only.
- There is no screen to view past sales.
