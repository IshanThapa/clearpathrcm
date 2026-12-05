# Startup cmd
conda activate ushealthcare












# US Healthcare RCM Website

Marketing website for a US revenue cycle management company offering **AR management**,
**medical billing** and **medical coding**.

- **Backend:** Python 3.12, FastAPI, SQLAlchemy 2
- **Frontend:** server-rendered Jinja2 templates, plain CSS, [htmx](https://htmx.org) (vendored, no React/no build step)
- **Databases (Docker images):** PostgreSQL 16 (leads, subscribers), Redis 7 (rate limiting), Adminer (DB browser)

## Quick start

```bash
cp .env.example .env        # then edit passwords and company details
docker compose up --build
```

| URL | What |
| --- | --- |
| http://localhost:8000 | Website |
| http://localhost:8000/admin | Leads dashboard (HTTP Basic, `ADMIN_USERNAME` / `ADMIN_PASSWORD`) |
| http://localhost:8080 | Adminer — System: PostgreSQL, Server: `db`, credentials from `.env` |
| http://localhost:8000/healthz | DB / Redis health JSON |

### Run the app on your host instead (databases still in Docker)

```bash
docker compose up -d db redis
python -m venv .venv && .venv\Scripts\activate      # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Pages

| Path | Page |
| --- | --- |
| `/` | Landing page: hero, services, live revenue-leak estimator, process, HIPAA, specialties, FAQ |
| `/services`, `/services/{ar-management,medical-billing,medical-coding}` | Service overview and detail pages |
| `/about`, `/contact` | Company and contact / free-audit request form |
| `/privacy`, `/hipaa`, `/terms` | Privacy Policy, HIPAA compliance program, Terms of Use |

## Where htmx is used

| Interaction | Endpoint | Swap |
| --- | --- | --- |
| Contact form submit with server-side validation | `POST /htmx/contact` | Form ↔ success card |
| Footer newsletter signup | `POST /htmx/subscribe` | Form ↔ thank-you |
| Revenue estimator (recalculates as you type) | `POST /htmx/estimate` | Result panel |
| Admin status filter | `GET /admin?status=` | Leads table (URL pushed) |
| Admin inline lead-status change | `POST /admin/leads/{id}/status` | Table row |

## Project layout

```
app/
  main.py          app factory, security headers, 404 page
  config.py        settings from environment / .env
  database.py      SQLAlchemy engine, session, table creation
  models.py        ContactRequest, Subscriber
  content.py       service, FAQ and specialty copy — edit marketing text here
  estimator.py     revenue estimator math
  ratelimit.py     Redis fixed-window rate limiter
  routers/         pages.py, forms.py (htmx), admin.py
  templates/       base.html, pages/, partials/ (htmx fragments), admin/
  static/          css/styles.css, js/htmx.min.js, img/favicon.svg
```

## Before going live

- Set strong `POSTGRES_PASSWORD` and `ADMIN_PASSWORD`, and your real company name, email, phone and address in `.env`.
- Have legal counsel review `/privacy`, `/hipaa` and `/terms`; they are templates.
- Replace the KPI targets and claims in `app/content.py` and the hero snapshot with figures you can substantiate.
- Remove `--reload` and the `./app` bind mount from `docker-compose.yml`, put the app behind a TLS-terminating reverse proxy, and stop publishing the Postgres/Redis/Adminer ports.
- Tables are created automatically on startup; add Alembic if you need schema migrations.
