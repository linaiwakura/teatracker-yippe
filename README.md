# tea tracker 
(does this imply that people who take masculinizing hrt are all brits?)

A small Django project: **scrape -> database -> pretty page**.
built to be read, taken apart, mangled if you would like. everything you'd want to change is in `config.py`.

## let's Run it!

    pip install -r requirements.txt
    python manage.py migrate
    python manage.py scrape          # reads config.py, fills the database
    python manage.py runserver       

Optional admin panel (browse/edit the rows by hand):

    python manage.py createsuperuser # then visit /admin

## where things actually live and do (read in the order shown here!)

| File | what does it do?? |
|------|--------------|
| `config.py` | settings! stuff like: sites, selectors, keywords, warning thresholds. |
| `tracker/models.py` | the `Listing` table, plus `level` / `stock_label` helpers the page uses. |
| `tracker/management/commands/scrape.py` | the scraper. `python manage.py scrape` runs `handle()`. |
| `tracker/views.py` | fetches rows, applies the region filter, hands them to the template. |
| `tracker/templates/tracker/base.html` | shared page shell: `<head>`, sidebar, and an empty `{% block content %}` slot. |
| `tracker/templates/tracker/_sidebar.html` | the left menu. its links come from `NAV` in `config.py`. |
| `tracker/templates/tracker/index.html`, `about.html`, `tracking.html` | the pages!! each one `{% extends "tracker/base.html" %}` and fills the slot. `about` and `tracking` as well as `description` are mostly hardcoded text you can edit. |
| `tracker/context.py` | builds the sidebar menu for every page from `NAV`. |
| `tracker/static/tracker/style.css` | ALL the styling!!! section 1 (THEME) has the colors, fonts, sizes, columns and animation speeds. |
| `tracker/urls.py`, `mysite/urls.py` | route `/` to the view. |
| `mysite/settings.py` | django boilerplate buzzword buzzword (database, installed apps). |
| `demo/*.html` | some fake vendor pages so we know it works before you point it at a real site. |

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

If the scrape finds 0 listings, the site probably loads products with JavaScript (FUCK JS)
(check the Network tab for a JSON endpoint), or your selectors don't match.
Respect each site's robots.txt and terms.

## here's a few things you could do to get a feel for this stuff!

- Change `LOW_THRESHOLD` to 50 and rescrape: more cards start glowing.
- Add a field to `Listing`, then `makemigrations` + `migrate`.
- Change `--critical`, `--columns` or `--radius` in the THEME block of `style.css`.
- Make the scraper store a history of checks instead of overwriting one row.

inspired by the beloveds at diyhrt.coffee <3
yes, the naming convention is intentional.