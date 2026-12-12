"""
Run with:  python manage.py scrape

For every source in config.py: download the page, pull out each product card,
and save it to the database.
"""
import re
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from django.conf import settings
from django.core.management.base import BaseCommand

import config
from tracker.models import Listing

HEADERS = {"User-Agent": "Mozilla/5.0 (personal stock tracker)"}


def fetch_html(url):
    """Get page HTML from the web, or from a local file if it isn't a URL."""
    if url.startswith(("http://", "https://")):
        resp = requests.get(url, headers=HEADERS, timeout=15)
        resp.raise_for_status()
        return resp.text
    return (Path(settings.BASE_DIR) / url).read_text(encoding="utf-8")


def text_of(card, selector):
    """Text of the first element matching selector inside card ('' if none)."""
    if not selector:
        return ""
    el = card.select_one(selector)
    return el.get_text(" ", strip=True) if el else ""


def parse_stock(stock_text):
    """Turn text like '2 left', '100+', 'In stock', 'Sold out' into (in_stock, quantity)."""
    lowered = stock_text.lower()
    if any(word in lowered for word in config.SOLD_OUT_WORDS):
        return False, 0
    match = re.search(r"\d[\d,]*", stock_text)
    if match:
        quantity = int(match.group().replace(",", ""))
        return quantity > 0, quantity
    return True, None  # available, but the site doesn't say how many


def wanted(title):
    if not config.KEYWORDS:
        return True
    return any(k.lower() in title.lower() for k in config.KEYWORDS)


class Command(BaseCommand):
    help = "Scrape every source in config.py into the database."

    def handle(self, *args, **options):
        for i, source in enumerate(config.SOURCES):
            if i:
                time.sleep(config.REQUEST_DELAY_SECONDS)
            self.stdout.write(f"-> {source['name']}  ({source['url']})")

            try:
                soup = BeautifulSoup(fetch_html(source["url"]), "html.parser")
            except Exception as err:  # one broken site shouldn't stop the others
                self.stderr.write(f"   FAILED: {err}")
                continue

            seen_titles = []
            for card in soup.select(source["item"]):
                title = text_of(card, source["title"])
                if not title or not wanted(title):
                    continue

                in_stock, quantity = parse_stock(text_of(card, source["stock"]))

                href = ""
                if source.get("link"):
                    a = card.select_one(source["link"])
                    if a and a.get("href"):
                        href = urljoin(source["url"], a["href"]) if source["url"].startswith("http") else a["href"]

                Listing.objects.update_or_create(
                    source=source["name"],
                    title=title,
                    defaults={
                        "region": source["region"],
                        "price": text_of(card, source["price"]),
                        "quantity": quantity,
                        "in_stock": in_stock,
                        "url": href if href.startswith("http") else "",
                    },
                )
                seen_titles.append(title)

            # anything we saw before but that vanished from the page is gone
            gone = Listing.objects.filter(source=source["name"]).exclude(title__in=seen_titles)
            gone.update(in_stock=False, quantity=0)

            self.stdout.write(self.style.SUCCESS(f"   {len(seen_titles)} listings saved"))
