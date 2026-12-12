# Django Blog

A Django-based blogging site with a public blog, category browsing, search, user accounts, and a management dashboard.

## Features

- Browse published and featured blog posts.
- View posts by category and search by title, summary, or body text.
- Register, log in, and access the dashboard.
- Manage blog posts, categories, and users from the dashboard.
- Upload featured images and add comments to posts.

## Requirements

- Python compatible with the pinned packages in `requirements.txt`
- pip

The project uses Django, SQLite, Pillow for image handling, and django-crispy-forms for form rendering.

## Setup

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### macOS or Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Creating a superuser is optional and provides access to Django's admin site.

Open <http://127.0.0.1:8000/> to view the site. The development server also provides:

- `/admin/` — Django admin
- `/dashboard/` — blog management dashboard
- `/register/` and `/login/` — account registration and login
- `/blogs/search/?keyword=django` — blog search

## Project layout

- `blog_main/` — project settings, root URL configuration, and account views
- `blogs/` — blog, category, and comment models and public blog views
- `dashboards/` — dashboard views, forms, and routes
- `about/` — about-page and social-link models
- `templates/` — public-site and dashboard templates
- `blog_main/static/` — project CSS and image assets
- `media/` — uploaded blog images

## Development notes

The default development configuration uses SQLite (`db.sqlite3`) and serves uploaded media locally. The settings are intended for local development; before deployment, configure a secure secret key, disable debug mode, and set up production database, static-file, and media hosting.
