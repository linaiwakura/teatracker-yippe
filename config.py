"""
THE ONLY FILE YOU NEED TO EDIT.

Everything about what gets scraped and how it's displayed lives here.
After changing it, run:   python manage.py scrape
(the website itself picks up display changes on the next page refresh)
"""

# ---------------------------------------------------------------------------
# 1. WHAT TO LOOK FOR
# ---------------------------------------------------------------------------
# Only listings whose title contains one of these words are kept (case-insensitive).
# Leave the list empty ([]) to keep every listing on the page.
KEYWORDS = ["switch", "keycap", "keyboard"]

# ---------------------------------------------------------------------------
# 2. WHERE TO LOOK
# ---------------------------------------------------------------------------
# One dict per website. The CSS selectors tell the scraper where things live
# on that site's page (right-click an element in your browser > Inspect).
#
#   name    : shown on the card as the vendor
#   region  : shown as a little tag, and used for the filter tabs (US, UK, INTL...)
#   url     : the page to scrape. A local file path works too (used by the demo).
#   item    : CSS selector matching EACH product card on the page
#   title   : selector (inside one card) for the product name
#   price   : selector (inside one card) for the price text
#   stock   : selector (inside one card) for the text that says how many are left
#   link    : OPTIONAL selector for an <a> inside the card (makes the title clickable)
#
SOURCES = [
    {
        "name": "CLACKHAUS",
        "region": "US",
        "url": "demo/clackhaus.html",
        "item": "div.product",
        "title": "h2.name",
        "price": "span.price",
        "stock": "span.stock",
        "link": "a.more",
    },
    {
        "name": "TASTATUR",
        "region": "INTL",
        "url": "demo/tastatur.html",
        "item": "li.card",
        "title": ".card-title",
        "price": ".card-price",
        "stock": ".card-qty",
        "link": None,
    },
    # Copy one of the blocks above, paste it here, and point it at a real site.
]

# ---------------------------------------------------------------------------
# 3. HOW TO READ "STOCK" TEXT
# ---------------------------------------------------------------------------
# If the stock text contains one of these, the item counts as sold out.
SOLD_OUT_WORDS = ["sold out", "out of stock", "unavailable", "0 left"]

# If the stock text has no number (e.g. just "In stock"), it still counts as
# available, but the card shows this label instead of a quantity.
UNKNOWN_QUANTITY_LABEL = "in stock"

# ---------------------------------------------------------------------------
# 4. WARNINGS (the special effects)
# ---------------------------------------------------------------------------
# quantity <= CRITICAL  ->  pink, blinking, label reads "last N"
# quantity <  LOW       ->  amber, glowing, label reads "N left"
CRITICAL_THRESHOLD = 1
LOW_THRESHOLD = 10

# Quantities at or above this are displayed as "100+" instead of the exact number.
BIG_NUMBER_CAP = 100

# ---------------------------------------------------------------------------
# 5. DISPLAY + SCRAPER BEHAVIOUR
# ---------------------------------------------------------------------------
SITE_NAME = "some tea?"   # shown at the top of the sidebar and in the browser tab
PAGE_TITLE = "in stock right now"   # heading on the home page
SHOW_SOLD_OUT = False        # True = also list sold-out items (dimmed)
REQUEST_DELAY_SECONDS = 2    # pause between websites, be polite

# ---------------------------------------------------------------------------
# 6. SIDEBAR MENU
# ---------------------------------------------------------------------------
# A list of (heading, [(link label, target), ...]) groups.
# target can be:
#   - a URL name from tracker/urls.py   ("index", "about", "tracking")
#   - a path on this site               ("/about/")
#   - a full address to another site    ("https://example.com")
# To add a new page: make the template, view and URL, then add a line here.
NAV = [
    ("// tea trackers", [
        ("home", "index"),
        ("what is this?", "tracking"),
    ]),
    ("// about", [
        ("about me! :P", "about"),
        ("what is tea?", "resources_hrt"),   # URL name from urls.py, in quotes
    ]),
]