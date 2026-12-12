from django.db import models

import config


class Listing(models.Model):
    """One product on one vendor's site. The scraper updates it on every run."""

    source = models.CharField(max_length=100)       # vendor name
    region = models.CharField(max_length=20)        # US / UK / INTL ...
    title = models.CharField(max_length=300)
    price = models.CharField(max_length=40, blank=True)   # kept as shown on the site
    quantity = models.IntegerField(null=True, blank=True)  # None = in stock, count unknown
    in_stock = models.BooleanField(default=True)
    url = models.URLField(max_length=500, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # the same title at the same vendor is the same listing
        unique_together = ("source", "title")
        ordering = ["title", "source"]

    def __str__(self):
        return f"{self.title} @ {self.source}"

    # --- display helpers: the template just asks for these -----------------
    @property
    def level(self):
        """'out', 'critical', 'low' or 'ok' -> becomes a CSS class."""
        if not self.in_stock:
            return "out"
        if self.quantity is None:
            return "ok"
        if self.quantity <= config.CRITICAL_THRESHOLD:
            return "critical"
        if self.quantity < config.LOW_THRESHOLD:
            return "low"
        return "ok"

    @property
    def stock_label(self):
        if not self.in_stock:
            return "sold out"
        if self.quantity is None:
            return config.UNKNOWN_QUANTITY_LABEL
        if self.level == "critical":
            return f"last {self.quantity}"
        if self.level == "low":
            return f"{self.quantity} left"
        if self.quantity >= config.BIG_NUMBER_CAP:
            return f"{config.BIG_NUMBER_CAP}+"
        return str(self.quantity)
