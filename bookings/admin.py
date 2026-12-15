from django.contrib import admin
from .models import Booking, BookingItem


class BookingItemInline(admin.TabularInline):
    model = BookingItem
    extra = 0
    readonly_fields = ('item_name', 'unit_price', 'quantity')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'business', 'customer_name', 'customer_phone', 'booking_date', 'time_slot', 'status', 'total_amount')
    list_filter = ('status', 'booking_date', 'business')
    search_fields = ('customer_name', 'customer_phone', 'business__name')
    list_editable = ('status',)
    inlines = [BookingItemInline]