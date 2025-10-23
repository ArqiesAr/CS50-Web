# CS50W — Django Projects Collection

This repository contains several CS50 Web (CS50W) Django projects collected together for submission and testing. Each project is a standalone Django project in its own folder.

Included projects (folders):

- `commerce/` — "commerce" (auctions) app (app: `auctions`).
- `mail/` — "project3" (mail) app (app: `mail`).
- `project4/` — "project4" (network) app (app: `network`).
- `Url-Shortner/` — "Arq" (URL shortener) app (app: `urlshortner`).
- `wiki/` — "wiki" (encyclopaedia) app (app: `encyclopedia`).

Quick overview

- Projects use SQLite by default (`db.sqlite3` inside each project directory).
- Projects were originally created with different Django versions. Check each project's `settings.py` header comment for the recommended Django version. If you encounter compatibility issues, install the Django version indicated in that file.

General instructions to run one project

1. Change to the project folder you want to run. Example: (Replace commerse with  projectname)

```sh
cd commerce
```

2. Create and activate a virtual environment (recommended):

```sh
python3 -m venv .venv
. .venv/bin/activate
```

3. Install Django (and other dependencies if provided). If a `requirements.txt` exists in the project folder, use that. Otherwise, install a recent Django or the version mentioned in the project's `settings.py` header.

```sh
pip install --upgrade pip
pip install django==5.2
```

4. Create and apply migrations:

```sh
python manage.py makemigrations
python manage.py migrate
```
(if running migrate shows error, delete all migration files/cache, and rerun "makemigrations", and "makemigrations commerse"[new command])

5. (Optional) Create a superuser to access the admin site:

```sh
python manage.py createsuperuser
```

6. Run the development server:

```sh
python manage.py runserver
```

7. Open a browser and visit `http://127.0.0.1:8000/` (or the URL printed by `runserver`). Admin site is at `http://127.0.0.1:8000/admin/`.



