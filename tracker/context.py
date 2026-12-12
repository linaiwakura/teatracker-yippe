"""
A context processor adds variables to EVERY template automatically.
Here it builds the sidebar menu from NAV in config.py, so no view has to.
"""
from django.urls import reverse

import config


def sidebar(request):
    groups = []
    for heading, links in config.NAV:
        items = []
        for label, target in links:
            if target.startswith(("http://", "https://")):
                url, external = target, True             # link to another website
            elif target.startswith("/"):
                url, external = target, False            # a raw path on this site
            else:
                url, external = reverse(target), False   # a URL name from urls.py
            items.append({
                "label": label,
                "url": url,
                "external": external,
                "active": (not external) and request.path == url,
            })
        groups.append({"heading": heading, "links": items})

    return {"nav": groups, "site_name": config.SITE_NAME}
