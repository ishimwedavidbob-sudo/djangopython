# Django Relationships Activity

Complete implementation of the three supplied hands-on tutorials: one-to-one (`User` to `Profile`), one-to-many (`User` to `Post`), and many-to-many (`Post` to `Tag`). The tutorial practice extensions are included: profile phone, post last-edited time, comments, tag display and prefetching, and tag deletion.

## Run locally

Requires Python 3.10+ and Django 5.2. From this directory:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Sign in at `/admin/`, create a few users, then use `/users/` to create profiles and start writing posts. Add tags at `/tags/`; post forms display tag checkboxes. Comments are added on each post detail page.

## Walkthrough URLs

- `/users/` profiles and user-to-post links
- `/profile/create/<user_id>/`, `/profile/<pk>/`, `/profile/<pk>/update/`, `/profile/<pk>/delete/`
- `/posts/`, `/users/<user_id>/posts/`, `/users/<user_id>/posts/add/`, `/posts/<pk>/`, `/posts/<pk>/update/`, `/posts/<pk>/delete/`
- `/tags/`, `/tags/add/`, `/tags/<pk>/`, `/tags/<pk>/delete/`

The project starts with a consolidated initial migration. Django's built-in auth migrations are applied automatically by `migrate`. The SQLite database is created locally and is not included.
