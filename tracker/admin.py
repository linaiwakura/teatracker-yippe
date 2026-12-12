from django.contrib import admin
from .models import Listing


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ("title", "source", "region", "price", "quantity", "in_stock", "updated_at")
    list_filter = ("source", "region", "in_stock")
    search_fields = ("title",)
