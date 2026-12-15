from django.contrib import admin
from .models import Wilaya, Category, Business


@admin.register(Wilaya)
class WilayaAdmin(admin.ModelAdmin):
    list_display = ('code', 'name_ar', 'name_fr')
    search_fields = ('code', 'name_ar', 'name_fr')
    ordering = ('code',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Business)
class BusinessAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'wilaya', 'owner', 'is_verified', 'is_featured', 'is_active')
    list_filter = ('category', 'wilaya', 'is_verified', 'is_featured', 'is_active')
    search_fields = ('name', 'phone', 'address', 'owner__username')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('is_verified', 'is_featured', 'is_active')