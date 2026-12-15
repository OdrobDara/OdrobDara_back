from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'phone', 'role', 'is_phone_verified', 'is_staff')
    list_filter = ('role', 'is_phone_verified', 'is_staff', 'is_active')
    search_fields = ('username', 'email', 'phone')
    fieldsets = UserAdmin.fieldsets + (
        ('معلومات إضافية (Wijha DZ)', {
            'fields': ('role', 'phone', 'is_phone_verified'),
        }),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('معلومات إضافية (Wijha DZ)', {
            'fields': ('role', 'phone', 'is_phone_verified'),
        }),
    )