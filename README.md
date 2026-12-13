# Django + django CMS

Dockerized Django project (MySQL + Mailcatcher) with a custom user model and
django CMS 5 installed on top.

## Stack

- **Django** 5.2 (Python 3.12 in Docker)
- **django CMS** 5.1 with recommended plugins
- **MySQL** 8.4
- **Mailcatcher** for local email testing (web UI at http://localhost:1080)

## Structure

```
django/
├── compose.yaml              # db (MySQL) + mailcatcher + web (Django)
├── Dockerfile
├── requirements.txt
├── manage.py
├── .dockerignore
├── .env.example
├── config/                   # project: settings (env-driven), urls, asgi, wsgi
├── templates/                # django CMS base template
│   └── cms-base.html
└── users/                    # custom app
    ├── models.py             # custom User (AbstractUser) + phone, email_verified
    ├── admin.py
    ├── migrations/0001_initial.py
    └── management/commands/create_superuser_if_missing.py
```

## Running

```bash
docker compose up -d --build
```

Start sequence: `migrate` → `create_superuser_if_missing` →
`create_home_page_if_missing` → `runserver`.

The site is served at http://localhost/ (mapped from the container's port 8000).
A Home page is created and published automatically on first start, so
http://localhost/ shows the CMS home page rather than django CMS's
"welcome" screen (that screen, and its redirect to the admin login, only
appears when no pages exist).

Useful commands:

```bash
docker compose logs -f web      # follow Django logs
docker compose down             # stop (keeps MySQL data)
docker compose down -v          # stop + wipe MySQL data volume
```

## Credentials

A superuser is created automatically from the `DJANGO_SUPERUSER_*` env vars:

- username: `admin`
- password: `admin`
- email: `admin@example.com`

Change the password and `SECRET_KEY` before any real use.

## django CMS

Installed packages (see `requirements.txt`):

- `django-cms` (core)
- `djangocms-text` — rich text plugin
- `djangocms-frontend` — Bootstrap 5 components
- `django-filer` — file/image management
- `djangocms-versioning` — draft/publish workflow
- `djangocms-alias` — reusable content blocks
- `djangocms-simple-admin-style` — admin theming
- plus transitive deps (`django-treebeard`, `django-sekizai`, `django-parler`, etc.)

### Configuration

- `config/settings.py` — CMS apps, middleware, template context processors,
  `SITE_ID`, `LANGUAGES`, `CMS_TEMPLATES`, `CMS_PERMISSION`,
  `THUMBNAIL_PROCESSORS`, `MEDIA_URL`/`MEDIA_ROOT`.
- `config/urls.py` — `admin/`, `accounts/`, `jsi18n/`, `filer/`, and the CMS
  catch-all (must stay last). No `i18n_patterns`, so CMS pages are served
  without a language prefix (e.g. `/page1/`).
- `templates/cms-base.html` — base template extending `bootstrap5/base.html`.

The custom user model app (`users`) is registered **before** `cms` in
`INSTALLED_APPS`, which django CMS requires when using a custom user model.

### Using it

- Admin: **http://localhost/admin/**
- Home page: **http://localhost/** (auto-created on first start)
- Other pages appear at their slug, e.g. **http://localhost/page1/**
- Log in and use the CMS toolbar to create/edit pages. The base template
  exposes the default "Page Content" placeholder.
- The home page is created by `create_home_page_if_missing` (idempotent);
  re-run it any time with
  `docker compose exec web python manage.py create_home_page_if_missing`.
- Verify the installation with:

```bash
docker compose exec web python manage.py cms check
```

### Migration note

`djangocms-link`'s MySQL migration chain has an upstream quirk: migration
`0018` expects to drop `anchor` and `external_link` columns that may already be
absent. On a fresh database these were reconciled manually so all migrations
complete. If you wipe the DB (`docker compose down -v`) and re-run from
scratch, this quirk may reappear — see the reconciliation note in the project
history for the two `ALTER TABLE` statements to re-apply.

## Accounts

User registration and login are available at:

- Register: **http://localhost/accounts/register/**
- Log in: **http://localhost/accounts/login/**
- Log out: **http://localhost/accounts/logout/** (POST)

Registration is handled by `users.forms.RegistrationForm` / `users.views.register`
(`users/urls.py`), using the custom `users.User` model. New users are logged in
automatically after registering and redirected to the site home.

## Email

Outbound email is routed to Mailcatcher (SMTP on port 1025). View messages at
http://localhost:1080.
