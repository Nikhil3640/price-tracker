# Price Tracker

An asynchronous Python pipeline that scrapes product pages, stores price history in a relational database, and is set up to run in Docker against PostgreSQL (or locally against SQLite).

## Features

* **Headless browser scraping** with Playwright (`scraper.py`) — renders JavaScript-heavy pages and pulls product data instead of relying on brittle static HTML parsing.
* **Network-level API interception** (`api\_interceptor.py`) — listens to background XHR/fetch responses in the browser and captures structured JSON payloads (e.g. `price`, `products`) directly from a site's own API, bypassing the need to parse rendered HTML at all.
* **Async database layer** built with SQLAlchemy's async ORM (`models.py`) — stores `Product` records and historical `PriceSnapshot` rows with a one-to-many relationship, so price history is tracked over time per product.
* **Dual database support** — SQLite via `aiosqlite` for local development, PostgreSQL via `asyncpg` for production (configured through `docker-compose.yml`).
* **DB inspection utility** (`read\_db.py`) — prints all tracked products and their full price-snapshot history to the console.
* **Containerized setup** — `Dockerfile` (built on Playwright's official image with browsers pre-installed) and `docker-compose.yml` spin up the app alongside a Postgres container.

## Tech Stack

* **Language:** Python (asyncio)
* **Browser automation:** Playwright
* **ORM / DB:** SQLAlchemy 2.x (async), PostgreSQL, SQLite
* **Config:** python-dotenv
* **Containerization:** Docker, Docker Compose

## Project Structure

```
price-tracker/
├── main.py              # Entry point — scrapes a target URL and persists the result
├── scraper.py            # Playwright-based scraper (title extraction, extensible)
├── api\_interceptor.py     # Intercepts and captures JSON API responses from the browser
├── models.py              # SQLAlchemy models (Product, PriceSnapshot) + async engine/session
├── read\_db.py             # CLI utility to print stored products and price history
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .env.example
```

## Getting Started

### Option 1: Run locally (SQLite)

```bash
git clone https://github.com/Nikhil3640/price-tracker.git
cd price-tracker
pip install -r requirements.txt
playwright install chromium

python main.py
```

This scrapes the configured target URL, initializes a local `tracker.db` SQLite file, and saves a product + price snapshot.

To view what's stored:

```bash
python read\_db.py
```

### Option 2: Run with Docker (PostgreSQL)

```bash
cp .env.example .env   # adjust values as needed
docker-compose up --build
```

This starts a Postgres container plus the tracker app, connected via the `DATABASE\_URL` defined in `docker-compose.yml`.

## Configuration

Environment variables (see `.env.example`):

|Variable|Description|
|-|-|
|`POSTGRES\_USER` / `POSTGRES\_PASSWORD` / `POSTGRES\_DB`|Postgres credentials used by the `db` service|
|`POSTGRES\_HOST` / `POSTGRES\_PORT`|Postgres connection details|
|`SCRAPE\_INTERVAL\_MINUTES`|Intended interval for scheduled scrape runs|
|`HEADLESS`|Whether Playwright launches the browser headlessly|

## Roadmap

* Wire up `apscheduler` (already in `requirements.txt`) to run scrapes on a recurring schedule instead of a single one-off run
* Support scraping a list of tracked URLs instead of a single hardcoded target
* Alerting when a product's price drops below its `target\_price`
* Extend `scraper.py` selectors to extract price/stock data generically across sites

