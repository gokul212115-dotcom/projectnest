# TechErrorClear

**Project development studio: mini projects, full projects, web apps, mobile apps, backend and documentation.**

- Live site: <https://projectnest-atii.onrender.com>
- Repository: <https://github.com/gokul212115-dotcom/projectnest>

## Table of contents

1. [About](#about)
2. [Features](#features)
3. [Tech stack](#tech-stack)
4. [Project structure](#project-structure)
5. [Local development](#local-development)
6. [Environment variables](#environment-variables)
7. [Email setup (Brevo)](#email-setup-brevo)
8. [Deployment (Render)](#deployment-render)
9. [Admin usage guide](#admin-usage-guide)
10. [Database and models](#database-and-models)
11. [URL reference](#url-reference)
12. [Design system](#design-system)
13. [Illustrations](#illustrations)
14. [Troubleshooting](#troubleshooting)
15. [Known limitations and future work](#known-limitations-and-future-work)
16. [Contributing](#contributing)
17. [Credits](#credits)
18. [License](#license)

## About

TechErrorClear is a small, home-based development studio. This is its business website, built with **Django 6**:

- Public pages: Home, About, Services, Gallery, Reviews, Booking
- Booking requests stored in the database, with admin moderation and email notifications
- Customer reviews with an approval queue
- Admin panel for services, gallery, reviews, bookings and business profile
- Custom SVG illustrations

The focus is clean code, honest pricing and working deliverables.

## Features

### Public pages

| Page | Route | What it shows |
|---|---|---|
| Home | `/` | Hero, stats, 3 featured services, 6 gallery previews, latest reviews, call to action |
| About | `/about/` | Story, mission, studio details, 3 value cards |
| Services | `/services/` | Active services with pricing and a 4-step "How it works" |
| Gallery | `/gallery/` | 6 portfolio tiles with category filters |
| Reviews | `/reviews/` | Average rating, approved reviews, submission form |
| Booking | `/booking/` | Booking form, studio details, booking notes |
| Booking thank-you | `/booking/thank-you/` | Confirmation with the customer's name |
| Review thank-you | `/reviews/thank-you/` | Review submission confirmation |

### Email notifications

| Trigger | Recipient | Subject |
|---|---|---|
| New booking | Admin | `[TechErrorClear] New booking â€” <name>` |
| New booking | Customer | `Thanks â€” we received your booking request` |
| New review | Admin | `[TechErrorClear] New review â€” <name> (Nâ˜…)` |
| New review | Reviewer | `Thanks for your review` |
| Booking confirmed | Customer | `[TechErrorClear] Booking confirmed` |
| Booking completed | Customer | `[TechErrorClear] Your project is complete` |
| Booking cancelled | Customer | `[TechErrorClear] Booking cancelled` |
| Review approved | Reviewer | `[TechErrorClear] Your review is live` |

Emails are sent through the **Brevo HTTP API** using [django-anymail](https://github.com/anymail/django-anymail), because Render's free tier blocks SMTP.

### Security

- CSRF tokens on every form
- Admin protected by Django authentication
- `DEBUG=False` in production
- `SECRET_KEY` read from an environment variable
- `ALLOWED_HOSTS` restricts which domains can serve the site
- Customer emails are never shown on public pages
- `autocomplete="new-password"` on the phone field to discourage browser autofill

## Tech stack

| Layer | Technology |
|---|---|
| Backend | Django 6.1 (Python 3.13 on Render, 3.15 locally) |
| Database | PostgreSQL (production), SQLite (local) |
| Static files | WhiteNoise (compressed, no CDN) |
| Email | django-anymail + Brevo HTTP API |
| Server | Gunicorn |
| Frontend | Vanilla HTML, CSS and JS; no build step |
| Fonts | Sora (headings), Space Grotesk (body), via Google Fonts |
| Illustrations | 12 hand-coded SVGs |
| Hosting | Render (free tier) |
| Version control | GitHub |

## Project structure

```text
my_professional_site/
â”œâ”€â”€ manage.py
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ .env.example               # Template for local env vars
â”œâ”€â”€ .gitignore
â”œâ”€â”€ README.md
â”œâ”€â”€ make_images.py             # Regenerates project-1..6.svg
â”œâ”€â”€ make_service_images.py     # Regenerates service-1..6.svg
â”œâ”€â”€ config/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ settings.py            # Env loading, email config, logging
â”‚   â”œâ”€â”€ urls.py                # Root URLconf
â”‚   â”œâ”€â”€ wsgi.py                # Used by Gunicorn
â”‚   â””â”€â”€ asgi.py
â”œâ”€â”€ business/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ apps.py
â”‚   â”œâ”€â”€ models.py              # 5 models
â”‚   â”œâ”€â”€ forms.py               # BookingForm, ReviewForm
â”‚   â”œâ”€â”€ views.py
â”‚   â”œâ”€â”€ urls.py
â”‚   â”œâ”€â”€ admin.py               # Includes status-change email hooks
â”‚   â”œâ”€â”€ notifications.py       # All email sending
â”‚   â”œâ”€â”€ context_processors.py  # Profile available to all templates
â”‚   â”œâ”€â”€ migrations/
â”‚   â”‚   â”œâ”€â”€ __init__.py
â”‚   â”‚   â””â”€â”€ 0001_initial.py
â”‚   â”œâ”€â”€ management/
â”‚   â”‚   â”œâ”€â”€ __init__.py
â”‚   â”‚   â””â”€â”€ commands/
â”‚   â”‚       â”œâ”€â”€ __init__.py
â”‚   â”‚       â””â”€â”€ seed_data.py   # Idempotent initial content
â”‚   â””â”€â”€ templatetags/
â”‚       â”œâ”€â”€ __init__.py
â”‚       â””â”€â”€ service_images.py  # Service slug â†’ SVG path
â”œâ”€â”€ templates/business/
â”‚   â”œâ”€â”€ base.html
â”‚   â”œâ”€â”€ home.html
â”‚   â”œâ”€â”€ about.html
â”‚   â”œâ”€â”€ services.html
â”‚   â”œâ”€â”€ gallery.html
â”‚   â”œâ”€â”€ booking.html
â”‚   â”œâ”€â”€ reviews.html
â”‚   â””â”€â”€ thank-you.html         # Shared by both thank-you routes
â””â”€â”€ static/
    â”œâ”€â”€ css/style.css          # ~1100 lines, no framework
    â”œâ”€â”€ js/script.js           # Mobile nav, gallery filter, scroll reveal
    â””â”€â”€ img/                   # Logos, favicon, project and service SVGs
```

## Local development

### Requirements

- Python 3.13+ (on Windows, `django-anymail` fails to install on 3.15 pre-releases)
- [uv](https://docs.astral.sh/uv/)
- Git
- A free Brevo account, only if you want real emails to send
- No Node.js needed

### Setup

```bash
git clone https://github.com/gokul212115-dotcom/projectnest.git
cd projectnest

uv venv --python 3.13

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

uv pip install -r requirements.txt

# Windows
copy .env.example .env
# macOS / Linux
cp .env.example .env
# Now edit .env

python manage.py migrate
python manage.py seed_data
python manage.py createsuperuser
python manage.py runserver
```

Site: <http://127.0.0.1:8000/>. Admin: <http://127.0.0.1:8000/admin/>.

### Python 3.15 on Windows

Either use Python 3.13 (matches Render), or skip anymail and print emails to the terminal by adding this to `.env`:

```env
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

### Useful commands

```bash
python manage.py runserver          # Dev server on port 8000
python manage.py makemigrations     # After model changes
python manage.py migrate            # Apply migrations
python manage.py seed_data          # Re-seed content
python manage.py createsuperuser    # Create admin user
python manage.py collectstatic      # Collect static files
python manage.py shell              # Django shell
python manage.py check              # System checks
python manage.py dbshell            # SQL shell
```

## Environment variables

Locally, `config/settings.py` loads `.env`. On Render, use the service's **Environment** tab.

| Variable | Required | Default | Description |
|---|---|---|---|
| `DJANGO_SECRET_KEY` | Production | Dev placeholder | Random, 60+ characters |
| `DJANGO_DEBUG` | No | `true` | Set to `false` on Render |
| `DJANGO_ALLOWED_HOSTS` | No | `127.0.0.1,localhost` | Render hostname is appended automatically |
| `DATABASE_URL` | Render | SQLite | Postgres URL |
| `PYTHON_VERSION` | Render | â€” | `3.13.0` |
| `BREVO_API_KEY` | For email | â€” | Starts with `xkeysib-` |
| `DEFAULT_FROM_EMAIL` | For email | â€” | Verified sender |
| `ADMIN_EMAIL` | For email | `DEFAULT_FROM_EMAIL` | Receives admin notifications |
| `DJANGO_SUPERUSER_USERNAME` | No | â€” | Creates admin on deploy |
| `DJANGO_SUPERUSER_EMAIL` | No | â€” | Creates admin on deploy |
| `DJANGO_SUPERUSER_PASSWORD` | No | â€” | Creates admin on deploy |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | No | Set from Render | Comma-separated |

Generate a secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Example `.env`:

```env
DJANGO_SECRET_KEY=your-random-string
DJANGO_DEBUG=true
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
# DATABASE_URL=postgres://user:pass@host:5432/dbname
BREVO_API_KEY=xkeysib-...
DEFAULT_FROM_EMAIL=techerrorclear@gmail.com
ADMIN_EMAIL=techerrorclear@gmail.com
```

## Email setup (Brevo)

Brevo's API runs over HTTPS (port 443), while Render's free tier blocks SMTP ports 25, 465 and 587. The free plan allows 300 emails a day.

1. Sign up at [brevo.com](https://www.brevo.com).
2. Go to **Senders & Domains â†’ Add a sender**, then click the verification link sent to that address.
3. Go to **SMTP & API â†’ API Keys** (not the SMTP tab) and copy the v3 key.
4. Set `BREVO_API_KEY`, `DEFAULT_FROM_EMAIL` and `ADMIN_EMAIL`.

The API key starts with `xkeysib-`. A key starting with `xsmtpsib-` is an SMTP key and will not work.

Test sending:

```bash
python manage.py sendtestemail your@email.com
```

No output means it was sent.

## Deployment (Render)

### First-time setup

1. Sign in to [render.com](https://render.com) with GitHub.
2. **New â†’ PostgreSQL**: name `projectnest-db`, region Singapore, Free instance. Copy the **Internal Database URL**.
3. **New â†’ Web Service**: connect the repo, runtime Python 3, branch `main`, region Singapore, Free instance.
4. Build command:

   ```bash
   pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate && python manage.py seed_data && (python manage.py createsuperuser --noinput || true)
   ```

5. Start command:

   ```bash
   gunicorn config.wsgi:application
   ```

6. Add environment variables:

   ```env
   DJANGO_DEBUG=false
   DJANGO_SECRET_KEY=<random>
   DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
   DATABASE_URL=<internal database url>
   PYTHON_VERSION=3.13.0
   BREVO_API_KEY=<key>
   DEFAULT_FROM_EMAIL=<verified sender>
   ADMIN_EMAIL=<verified sender>
   DJANGO_SUPERUSER_USERNAME=admin
   DJANGO_SUPERUSER_EMAIL=<your email>
   DJANGO_SUPERUSER_PASSWORD=<strong password>
   ```

7. Deploy.

Pushing to `main` redeploys automatically. To deploy by hand: **Manual Deploy â†’ Deploy latest commit**.

A successful build log shows the dependencies installing, static files copied, migrations applied, seed data created, and then "Your service is live".

### Free tier limits

- The web service sleeps after 15 minutes without traffic and can take up to about a minute to wake.
- **Free PostgreSQL expires 30 days after creation.** There is a 14-day grace period to upgrade before the data is deleted. There are no backups.
- The filesystem is temporary, so uploaded media is lost on redeploy. This is why the illustrations are committed to the repo.

## Admin usage guide

Log in at `/admin/`.

### Business profile

One record (`pk=1`) feeds the whole site: identity, story and mission, contact details, social links, logo, hero image, homepage stats (JSON) and booking notes (one per line).

### Services

Set title, unique slug, description, price (blank shows "On request"), duration, optional image, `featured` (show on homepage), `is_active` (show anywhere) and `order` (lower appears first).

### Bookings

| Status | Effect |
|---|---|
| New | Default after submission |
| Confirmed | Emails the customer a confirmation |
| Completed | Emails the customer, with a review link |
| Cancelled | Emails the customer a cancellation notice |

Only status changes send these emails. Bookings can be filtered and searched by name, email or phone.

### Reviews

New reviews are hidden until approved. Approving one publishes it and emails the reviewer. Bulk approve and unapprove are available.

## Database and models

| Model | Fields |
|---|---|
| `BusinessProfile` | name, tagline, headline, intro, story, mission, phone, phone_href, email, address, hours, instagram_url, facebook_url, twitter_url, logo, hero_image, stats, booking_notes |
| `Service` | title, slug, description, price, duration, image, featured, is_active, order |
| `GalleryImage` | title, caption, category, image, order |
| `Booking` | name, email, phone, service (FK), preferred_date, preferred_time, message, status, created_at |
| `Review` | name, email, rating (1â€“5), text, approved, created_at |

`GalleryImage` is not yet connected to the gallery page, which uses the static `project-*.svg` files.

## URL reference

Public routes are listed under [Features](#features).

| Admin URL | Purpose |
|---|---|
| `/admin/` | Dashboard and login |
| `/admin/business/businessprofile/1/change/` | Business profile |
| `/admin/business/service/` | Services |
| `/admin/business/galleryimage/` | Gallery images |
| `/admin/business/booking/` | Bookings |
| `/admin/business/review/` | Review moderation |

Static assets are served from `/static/css/`, `/static/js/` and `/static/img/`.

## Design system

| Token | Hex | Use |
|---|---|---|
| `--bg` | `#fbf8f4` | Page background |
| `--surface` | `#ffffff` | Cards and panels |
| `--ink` | `#17171a` | Primary text |
| `--ink-soft` | `#3b3a38` | Secondary text |
| `--muted` | `#6d6a65` | Tertiary text |
| `--accent` | `#b5763a` | Brand brown |
| `--accent-strong` | `#8f5a26` | Darker brown |
| `--accent-soft` | `#f3e6d7` | Pale brown |
| `--border` | `#e7e1d8` | Borders |
| `--dark` | `#121214` | Hero and CTA bands |
| `--dark-soft` | `#1c1c20` | Footer |

- **Type:** Sora for headings, Space Grotesk for body. Base size 16px (15px at 480px and below), line height 1.65.
- **Breakpoints:** 480px, 720px, 900px, 1024px.
- **Motion:** scroll reveal on `[data-reveal]` and hover lifts, disabled when reduced motion is preferred.
- **Accessibility:** skip link, `:focus-visible` outlines, ARIA labels on icon buttons, semantic HTML.

## Illustrations

| Number | `project-N.svg` (gallery) | `service-N.svg` (service) | Service slug |
|---|---|---|---|
| 1 | Inventory dashboard | Mini project | `mini-project` |
| 2 | Attendance tracker | Full project | `full-project` |
| 3 | College management | Web application | `web-app` |
| 4 | Expense tracker | Mobile app | `mobile-app` |
| 5 | Booking REST API | Database and backend | `backend` |
| 6 | Salon booking site | Documentation | `documentation` |

Regenerate them with:

```bash
python make_images.py
python make_service_images.py
```

`business/templatetags/service_images.py` maps slugs to images. An unknown slug falls back to `service-1.svg`, and an uploaded image takes priority.

## Troubleshooting

| Problem | Cause and fix |
|---|---|
| `No module named 'anymail'` | Python 3.15 pre-release. Use 3.13, or the console email backend. |
| `Cannot GET /services.html` | VS Code Live Server is answering on port 5500. Stop it and use Django on port 8000. |
| `DisallowedHost` | Check `DJANGO_ALLOWED_HOSTS`. The Render hostname is appended by `settings.py`. |
| CSRF verification failed | Check that `settings.py` adds `https://<Render hostname>` to `CSRF_TRUSTED_ORIGINS`. |
| Emails missing, no error | Check `BREVO_API_KEY`. `_is_configured()` in `notifications.py` must check `ANYMAIL['BREVO_API_KEY']`, not `EMAIL_HOST_USER`. |
| `Sender not verified` | Verify `DEFAULT_FROM_EMAIL` in Brevo. |
| Email or worker timeout | Use `anymail.backends.brevo.EmailBackend`, not SMTP. |
| Database stopped working | The free database may have expired. Upgrade it, or move to another Postgres host and update `DATABASE_URL`. |
| `STATIC_ROOT` error | Set `STATIC_ROOT = BASE_DIR / 'staticfiles'` and add the WhiteNoise middleware. |
| `That username is already taken` | Harmless on repeat deploys. |
| `'service_images' is not a registered tag library` | The file must be in `business/templatetags/`, next to `__init__.py`. |
| Service cards show placeholder text | Replace the `media-placeholder` div with the `<img>` using `service_image`, and add `{% load service_images %}`. |
| `Ã¢â‚¬"` in titles | Encoding mismatch. Save files as UTF-8. |
| Phone field shows saved numbers | Browser autofill. Clear saved entries in browser settings. |
| Git says "nothing to commit" | Save the file, then run `git status`. |
| `User canceled device code authentication` | Run `git push` again and finish the browser sign-in. |

## Known limitations and future work

**Not yet implemented:** custom domain, `robots.txt` and sitemap, Open Graph tags, contact page, blog, WhatsApp button, spam protection, analytics, and `GalleryImage` wiring with uploads.

**Possible improvements:** static file cache-busting, email verification for reviews, rate limiting on forms, founder profiles, multi-language support and a customer portal.

## Contributing

Open an issue first, then submit a pull request with a clear description.

- Vanilla HTML, CSS and JS; no frameworks or build step
- Styles go in `static/css/style.css`
- Prefer a few lines of Python over a new library
- Run `python manage.py check` before pushing

## Credits

Built with Django, django-anymail and Brevo. Fonts: Sora and Space Grotesk. Hosted on Render with PostgreSQL. All illustrations are hand-coded SVG.

## License

Copyright Â© 2026 TechErrorClear. All rights reserved.

Founders: Gokul&Gokila