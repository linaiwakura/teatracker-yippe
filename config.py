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
KEYWORDS = ["testosterone undecanoate", "testosterone cypionate", "testosterone enanthate", "testosterone gel", "cernos",]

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
    { #injectables
    "name": "Dragon Ordnance",
    "region": "INTL (Chinese Warehouse)",
    "url": "https://dragonordnance.com/category?tid=11",
    "item":  "table.price-table tbody tr",   # every row in the table
    "title": "td:nth-child(2)",              # 2nd cell: link text + the "250mg/20ml" span
    "price": "td:nth-child(6)",              # 6th cell: US$68.0
    "stock": "td:nth-child(4)",              # 4th cell: "In stock"
    "link":  "td:nth-child(2) a",            # the <a> holding the /goods?code=... href
    },
    { #injectables
    "name": "Purple Panda Labs",
    "region": "INTL",
    "url": "https://purplepandalabs.io/list?tid=15",
    "item":  "table.category-goods-list tr.category-goods-content",
    "title": "div.category-goods-item-title a",  # looks at the category
    "price": "td:nth-child(3)",          # price, in us tho
    "stock": "td.item-goods-stock",      # stock, a lot
    "link":  "div.category-goods-item-title a",   # first link inside the row
    },
    { #injectables
    "name": "DashPCT (Injectables)",
    "region": "INTL (Indian Warehouse)",
    "url": "https://dashpct.com/category?tid=39",
    "item":  "table.price-table tbody tr",   # every row in the table
    "title": "td:nth-child(2)",              # 2nd cell: link text + the "250mg/20ml" span
    "price": "td:nth-child(6)",              # 6th cell: US$68.0
    "stock": "td:nth-child(4)",              # 4th cell: "In stock"
    "link":  "td:nth-child(2) a",            # the <a> holding the /goods?code=... href
    },
    { #injectables deus medical
    "name": "DashPCT Deus Medical",
    "region": "INTL (Indian Warehouse)",
    "url": "https://dashpct.com/category?tid=67",
    "item":  "table.price-table tbody tr",   # every row in the table
    "title": "td:nth-child(2)",              # 2nd cell: link text + the "250mg/20ml" span
    "price": "td:nth-child(6)",              # 6th cell: US$68.0
    "stock": "td:nth-child(4)",              # 4th cell: "In stock"
    "link":  "td:nth-child(2) a",            # the <a> holding the /goods?code=... href
    },
    # Copy one of the blocks above, paste it here, and point it at a real site.
]

# ---------------------------------------------------------------------------
# 3. HOW TO READ "STOCK" TEXT
# ---------------------------------------------------------------------------
# If the stock text contains one of these, the item counts as sold out.
SOLD_OUT_WORDS = ["sold out", "out of stock"]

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
BIG_NUMBER_CAP = 250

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