# Reading List

A small, server-rendered Django app for keeping a personal reading list. Books are shown by title and author, and each one can be marked **To read**, **Reading**, or **Finished**.

## Run locally

Python 3.10 or newer is required.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in a browser.

The first migration creates `db.sqlite3` in the project directory and adds three starter books. They are not added again if you remove them. All subsequent changes are saved in that SQLite file, so the list remains available after stopping and restarting the server.

Use **Add a book** to create an entry. Each book has **Edit** and **Remove** links, plus a status selector and **Save status** button on the main screen. Removing a book asks for confirmation first.

This is a local, single-user app without sign-in or external data services.

## Checks

With the virtual environment activated, run:

```sh
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

The system check passed, the migration check reported no changes, and all 9 tests passed. A separate round trip against the running development server loaded the three starter books, added and edited a temporary book, changed its status, and removed it using the same CSRF-protected HTTP forms as the browser interface.
