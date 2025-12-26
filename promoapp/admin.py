from django.contrib import admin

from .models import Item, ItemCategory, PromoRule, SiteUser

admin.site.register(
    [
        Item,
        ItemCategory,
        SiteUser,
        PromoRule,
    ]
)
