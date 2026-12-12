# stocktracker

A small Django project: **scrape -> database -> pretty page**.
Built to be read and taken apart. Everything you'd want to change is in `config.py`.

## Run it

    pip install -r requirements.txt
    python manage.py migrate
    python manage.py scrape          # reads config.py, fills the database
    python manage.py runserver       # open http://127.0.0.1:8000

Optional admin panel (browse/edit the rows by hand):

    python manage.py createsuperuser # then visit /admin

## Where things live (read in this order)

| File | What it does |
|------|--------------|
| `config.py` | Your settings: sites, selectors, keywords, warning thresholds. |
| `tracker/models.py` | The `Listing` table, plus `level` / `stock_label` helpers the page uses. |
| `tracker/management/commands/scrape.py` | The scraper. `python manage.py scrape` runs `handle()`. |
| `tracker/views.py` | Fetches rows, applies the region filter, hands them to the template. |
| `tracker/templates/tracker/base.html` | Shared page shell: `<head>`, sidebar, and an empty `{% block content %}` slot. |
| `tracker/templates/tracker/_sidebar.html` | The left menu. Its links come from `NAV` in `config.py`. |
| `tracker/templates/tracker/index.html`, `about.html`, `tracking.html` | The pages. Each one `{% extends "tracker/base.html" %}` and fills the slot. `about` and `tracking` are mostly hardcoded text you can edit. |
| `tracker/context.py` | Builds the sidebar menu for every page from `NAV`. |
| `tracker/static/tracker/style.css` | ALL the styling. Section 1 (THEME) has the colors, fonts, sizes, columns and animation speeds. |
| `tracker/urls.py`, `mysite/urls.py` | Route `/` to the view. |
| `mysite/settings.py` | Django boilerplate (database, installed apps). |
| `demo/*.html` | Fake vendor pages so it works before you point it at a real site. |

## Adding a new page

1. Copy `about.html` to `tracker/templates/tracker/yourpage.html` and edit the text.
2. In `tracker/views.py` add: `def yourpage(request): return render(request, "tracker/yourpage.html")`
3. In `tracker/urls.py` add: `path("yourpage/", views.yourpage, name="yourpage")`
4. In `config.py`, add `("Your page", "yourpage")` to a group in `NAV`.

## Pointing it at a real site

1. Open the product page in your browser, right-click a product card > Inspect.
2. Find the selector for one card (`item`) and for the title / price / stock text inside it.
3. Add a block to `SOURCES` in `config.py`, set `url` to the page address.
4. `python manage.py scrape`

If the scrape finds 0 listings, the site probably loads products with JavaScript
(check the Network tab for a JSON endpoint), or your selectors don't match.
Respect each site's robots.txt and terms.

## Try this to learn

- Change `LOW_THRESHOLD` to 50 and rescrape: more cards start glowing.
- Add a field to `Listing`, then `makemigrations` + `migrate`.
- Change `--critical`, `--columns` or `--radius` in the THEME block of `style.css`.
- Make the scraper store a history of checks instead of overwriting one row.
