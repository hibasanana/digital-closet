from django.contrib import admin
from .models import ClothingItem, Outfit


@admin.register(ClothingItem)
class ClothingItemAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'user',
        'category',
        'color',
        'brand',
        'season',
        'price',
        'times_worn',
        'is_favorite',
    )

    list_filter = (
        'category',
        'season',
        'is_favorite',
        'user',
    )

    search_fields = (
        'name',
        'brand',
        'color',
        'occasion',
        'user__username',
    )

    ordering = (
        '-created_at',
    )


@admin.register(Outfit)
class OutfitAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'user',
        'occasion',
        'created_at',
    )

    list_filter = (
        'occasion',
        'user',
    )

    search_fields = (
        'name',
        'occasion',
        'user__username',
    )

    filter_horizontal = (
        'items',
    )

    ordering = (
        '-created_at',
    )