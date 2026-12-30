"""Online Library Management System (learning project).
Python + SQLite: books, members, issue and return books.
Run:  python main.py          (interactive menu)
      python main.py --demo   (quick self-check with sample data)
"""
import sqlite3, sys
from datetime import date, timedelta

DB = "library.db"

def connect():
    con = sqlite3.connect(DB)
    con.executescript("""
    CREATE TABLE IF NOT EXISTS books(
      id INTEGER PRIMARY KEY, title TEXT, author TEXT, copies INTEGER);
    CREATE TABLE IF NOT EXISTS members(
      id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE);
    CREATE TABLE IF NOT EXISTS loans(
      id INTEGER PRIMARY KEY, book_id INTEGER, member_id INTEGER,
      issued_on TEXT, due_on TEXT, returned_on TEXT);
    """)
    return con

def add_book(con, title, author, copies=1):
    con.execute("INSERT INTO books(title,author,copies) VALUES(?,?,?)",
                (title, author, copies)); con.commit()

def add_member(con, name, email):
    con.execute("INSERT OR IGNORE INTO members(name,email) VALUES(?,?)",
                (name, email)); con.commit()

def search(con, word):
    return con.execute(
        "SELECT id,title,author,copies FROM books WHERE title LIKE ? OR author LIKE ?",
        (f"%{word}%", f"%{word}%")).fetchall()

def issue(con, book_id, member_id):
    row = con.execute("SELECT copies FROM books WHERE id=?", (book_id,)).fetchone()
    if not row or row[0] < 1:
        return "Book not available."
    con.execute("UPDATE books SET copies=copies-1 WHERE id=?", (book_id,))
    con.execute("INSERT INTO loans(book_id,member_id,issued_on,due_on) VALUES(?,?,?,?)",
                (book_id, member_id, str(date.today()),
                 str(date.today() + timedelta(days=14))))
    con.commit(); return "Book issued. Due in 14 days."

def return_book(con, loan_id):
    row = con.execute("SELECT book_id FROM loans WHERE id=? AND returned_on IS NULL",
                      (loan_id,)).fetchone()
    if not row: return "Loan not found or already returned."
    con.execute("UPDATE loans SET returned_on=? WHERE id=?", (str(date.today()), loan_id))
    con.execute("UPDATE books SET copies=copies+1 WHERE id=?", (row[0],))
    con.commit(); return "Book returned. Thank you!"

def demo(con):
    add_book(con, "Clean Code", "Robert Martin", 2)
    add_book(con, "Python Crash Course", "Eric Matthes", 3)
    add_member(con, "Demo Member", "demo@example.com")
    print("Search 'python':", search(con, "python"))
    print(issue(con, 1, 1)); print(return_book(con, 1))
    print("Books now:", con.execute("SELECT * FROM books").fetchall())

def menu(con):
    while True:
        print("\n1 Add book  2 Add member  3 Search  4 Issue  5 Return  6 Exit")
        c = input("Choice: ").strip()
        if c == "1": add_book(con, input("Title: "), input("Author: "), int(input("Copies: ") or 1))
        elif c == "2": add_member(con, input("Name: "), input("Email: "))
        elif c == "3": print(search(con, input("Search word: ")))
        elif c == "4": print(issue(con, int(input("Book ID: ")), int(input("Member ID: "))))
        elif c == "5": print(return_book(con, int(input("Loan ID: "))))
        elif c == "6": break

if __name__ == "__main__":
    con = connect()
    demo(con) if "--demo" in sys.argv else menu(con)
