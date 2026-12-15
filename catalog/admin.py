from django.contrib import admin
from .models import CatalogItem


@admin.register(CatalogItem)
class CatalogItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'business', 'price', 'is_available', 'created_at')
    list_filter = ('is_available', 'business__category', 'business__wilaya')
    search_fields = ('name', 'description', 'business__name')
    list_editable = ('price', 'is_available')