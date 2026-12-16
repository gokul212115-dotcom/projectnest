# Atelier & Co. — Django business website

A responsive black-and-gold business website with service listings, work gallery, booking requests, WhatsApp contact, customer reviews, and Django admin management. The brand is intentionally generic: set your real business details in the admin **Site profile** before launch.

## Requirements

- Python 3.10+
- pip

## Run locally

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the site and `http://127.0.0.1:8000/admin/` to manage it. Add a **Site profile**, then add services, gallery images, and approved reviews. Booking requests are saved for admin review; reviews stay hidden until approved.

## Frontend-only preview

Open `frontend/index.html` directly in a browser for the static HTML/CSS/JavaScript version. To serve it at localhost, run `py -m http.server 5500 --directory frontend` from the project folder and visit `http://localhost:5500/`. The standalone HTML pages are in `frontend/`, its stylesheet is `frontend/css/style.css`, and its JavaScript is `frontend/js/script.js`. These assets are separate from Django's `static/` assets. This preview uses sample content; booking and review forms show a demo notice and do not save submissions. Use the Django pages when you need working database-backed forms and admin-managed content.

## Main sections

- Home and business story
- Services managed in Django admin
- Image gallery with admin uploads
- Booking requests with date validation and admin status workflow
- WhatsApp link (set the international-format digits in Site profile)
- Customer reviews with moderation
- Responsive mobile navigation and layout

## Before deployment

Set `DJANGO_SECRET_KEY` to a strong secret, `DJANGO_DEBUG=false`, and `DJANGO_ALLOWED_HOSTS` to your domain. Configure HTTPS, a production database, static-file hosting, and durable media storage. SQLite is configured for local development; Django admin is the protected management dashboard.
