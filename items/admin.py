from django.contrib import admin
from .models import Item, Claim


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "item_type",
        "category",
        "location",
        "owner",
        "is_resolved",
    )

    list_filter = (
        "item_type",
        "category",
        "is_resolved",
    )

    search_fields = (
        "title",
        "description",
        "location",
        "owner__username",
    )


@admin.register(Claim)
class ClaimAdmin(admin.ModelAdmin):
    list_display = (
        "item",
        "claimant",
        "status",
        "created_at",
    )

    list_filter = ("status",)

    search_fields = (
        "item__title",
        "claimant__username",
        "message",
    )