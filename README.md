# Contact Management System

A command-line application that replaces a company's spreadsheet-based contact list — add, search, update, delete, filter, and sort contacts, with everything backed by a real SQLite database instead of JSON files.

Built with Python as a learning project to move away from in-memory Python lists and start thinking in SQL — every operation is a query against `contacts.db`, not a loop over an object list.

---

## What it does

You get a menu with 9 options when you run the app:

```
=====================================
     Contact Management System
=====================================
1. Add Contact
2. View All Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Filter Contacts
7. Sort Contacts
8. Contact Statistics
9. Exit
```

Each contact has a Contact ID, first name, last name, phone, email, company, job title, city, and a creation timestamp. Phone and email must be unique across all contacts.

There's no save step — every add, update, and delete is committed to `contacts.db` immediately, so the data is already durable the moment you do it.

---

## How to run it

You just need Python 3 — `sqlite3` is part of the standard library, no external packages required.

```bash
python3 main.py
```

The database file (`contacts.db`) and its table are created automatically on first run.

---

## Project structure

```
contact_management_system/
├── main.py               # Entry point — menu loop and all user input/output
├── Contact.py             # Contact class — represents one contact record
├── Contact_Manager.py     # All business logic — every SQL query lives here
├── Database.py            # Owns the SQLite connection, cursor, and table creation
└── contacts.db            # Auto-created on first run
```

### How the files relate to each other

- **`Database.py`** opens the connection to `contacts.db`, creates the `contacts` table if it doesn't exist, and exposes the shared connection and cursor. It's the only file that knows the database file name.
- **`Contact.py`** is the blueprint for a single contact — first name, last name, phone, email, company, job title, city, and date. It's a plain Python object; it never talks to the database. `Contact_Manager` builds one from each row it reads back.
- **`Contact_Manager.py`** owns the SQLite cursor and connection (borrowed from `Database`) and does all the real work — every `INSERT`, `SELECT`, `UPDATE`, and `DELETE` in the app lives here, one method per menu option.
- **`main.py`** never touches SQL. It collects input, calls a method on `Contact_Manager`, and prints whatever comes back.

---

## Features

- **Add contact** — Enter name, phone, email, company, job title, and city. Contact ID is generated with `uuid4()`. Rejected if the phone or email already exists (SQLite's `UNIQUE` constraint does the enforcing).
- **View all contacts** — Lists every contact alphabetically by first name.
- **Search contact** — Find by Contact ID, first name, last name, phone, or email — any one of them, independently.
- **Update contact** — Change any combination of name, phone, email, company, job title, or city. Leave a field blank to skip it — blanks don't overwrite existing data.
- **Delete contact** — Confirms with the user before deleting.
- **Filter contacts** — By company, city, or job title — shows every contact matching that value.
- **Sort contacts** — By first name, last name, company, or date created, ascending or descending.
- **Contact statistics** — Total contacts, number of distinct companies, number of distinct cities, and the newest and oldest contact by creation time.
- **Persistent storage** — Every operation is written straight to `contacts.db` via a committed SQL statement. Nothing lives only in memory.

---

## What I learned building this

- **Think in SQL, not in lists.** The whole point of this project was to stop asking "how do I search this list?" and start asking "what query returns what I need?" — `WHERE first_name = ?`, `ORDER BY created_at DESC LIMIT 1`, `COUNT(DISTINCT company)` instead of Python loops and filters.
- **Rows from a cursor are plain tuples, not your objects.** `fetchone()` / `fetchall()` hand back raw tuples indexed by column position — they don't magically become `Contact` objects. Forgetting to map `row[1]` → `first_name`, `row[5]` → `company`, etc. before using dot-attribute access fails with `AttributeError: 'tuple' object has no attribute 'first_name'`.
- **Always parameterize — `?`, never an f-string, in SQL.** Splicing a value straight into the query string (`f"WHERE company == {company}"`) doesn't just risk SQL injection, it actively breaks: SQLite parses an unquoted value like `MultiqOS` as a column name and raises `no such column: MultiqOS`. A UUID like `6def3a13-...` is even worse — the hyphens get parsed as subtraction. `cursor.execute("... WHERE company = ?", (company,))` avoids both problems.
- **A closing paren in the wrong place silently drops your parameters.** `cursor.execute("""...""")​, (a, b, c)` closes the `execute()` call right after the SQL string — the tuple after the comma becomes a separate, unused expression, and the query runs with zero bindings even though it clearly has placeholders.
- **`COALESCE(?, column)` only works if you pass `NULL`, not `""`.** An empty string is a real value to SQL, not "no value" — `COALESCE(?, city)` with `?` bound to `""` overwrites `city` with a blank. To make "leave it blank to skip" actually skip, empty strings from the input prompts need to become `None` in Python before they hit the query.
- **`fetchmany()` with no argument isn't "give me one row."** It returns up to `cursor.arraysize` rows (default 1) as a *list*. For "give me exactly one record," `fetchone()` combined with `ORDER BY ... LIMIT 1` is the right tool.
- **Sorting text dates only works if the text sorts the way the dates do.** Storing `created_at` as `DD-MM-YYYY` means `ORDER BY created_at` sorts alphabetically, not chronologically — `05-03-2026` (March) sorts before `20-01-2026` (January) because `'0' < '2'`. ISO format (`YYYY-MM-DD`) fixes this because lexicographic order and chronological order become the same thing.
- **A column name typo in a query fails loudly, but only when that code path actually runs.** A query built against a `date` column when the schema's actual column is `created_at` doesn't get caught by just reading the code — it needed an end-to-end run to surface `sqlite3.OperationalError: no such column: date`.
- **Editing a source file doesn't affect an already-running process.** Python loads and compiles a module once, at import time. If you edit `Contact_Manager.py` while `main.py` is already sitting in its `while True` loop, that running process keeps using the old code in memory until you exit and restart it.
- **An executed-but-uncommitted statement isn't automatically undone.** A `DELETE` or `UPDATE` that runs but is never followed by `commit()` (or an explicit `rollback()`) stays staged in the transaction — it can get swept in by some unrelated `commit()` call later, which is worse than either committing or rolling back immediately.
