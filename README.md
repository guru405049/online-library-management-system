# Online Library Management System

A learning project by **Poojala Saiguru** (based on my resume project:
Python, PHP, SQL). This runnable version uses Python + SQLite.

## Features
- Add books and members
- Search books by title or author (SQL `LIKE`)
- Issue a book (copies decrease, due date = today + 14 days)
- Return a book (copies increase)

## Tech
Python 3, SQLite (relational tables: `books`, `members`, `loans`)

## How to run
```bash
python main.py --demo   # quick check with sample data
python main.py          # interactive menu
```

## What I am learning
Relational schema design, SQL queries, CRUD operations and Python functions.
This is a learning project, not a production system.
