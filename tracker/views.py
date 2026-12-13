from django.shortcuts import render

import config
from .models import Listing


def index(request):
    listings = Listing.objects.all().order_by("-in_stock", "title", "source")
    if not config.SHOW_SOLD_OUT:
        listings = listings.filter(in_stock=True)

    # Filter tabs: ?region=US
    current = request.GET.get("region", "")
    regions = []
    for region in sorted({l.region for l in listings}):
        regions.append({"name": region, "count": sum(1 for l in listings if l.region == region)})
    total = len(listings)

    if current:
        listings = [l for l in listings if l.region == current]

    return render(request, "tracker/index.html", {
        "title": config.PAGE_TITLE,
        "listings": listings,
        "regions": regions,
        "total": total,
        "current": current,
        "last_run": max((l.updated_at for l in Listing.objects.all()), default=None),
    })


def about(request):
    # Static page: nothing to fetch, just show the template.
    return render(request, "tracker/about.html")

def resources_hrt(request):
    # static page too!
    return render(request, "tracker/description.html")


def tracking(request):
    # Mostly static text, plus a few values pulled from config.py.
    return render(request, "tracker/tracking.html", {
        "keywords": config.KEYWORDS,
        "sources": config.SOURCES,
        "low": config.LOW_THRESHOLD,
        "critical": config.CRITICAL_THRESHOLD,
    })
