from django.db import models
from django.conf import settings
from directory.models import Business


class Booking(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'قيد الانتظار'
        CONFIRMED = 'confirmed', 'مؤكد'
        COMPLETED = 'completed', 'مكتمل'
        CANCELLED = 'cancelled', 'ملغى'

    business = models.ForeignKey(
        Business,
        on_delete=models.CASCADE,
        related_name='bookings',
        verbose_name="المنشأة"
    )
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='bookings',
        verbose_name="الزبون"
    )
    customer_name = models.CharField(max_length=150, verbose_name="اسم الزبون")
    customer_phone = models.CharField(max_length=20, verbose_name="رقم هاتف الزبون")
    service_name = models.CharField(max_length=150, verbose_name="اسم الخدمة")


    booking_date = models.DateField(verbose_name="تاريخ الحجز أو التنفيذ")
    time_slot = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="الفترة أو الساعة"
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="حالة الطلب"
    )
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name="المبلغ الإجمالي (دج)"
    )
    notes = models.TextField(blank=True, verbose_name="ملاحظات إضافية")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "حجز / طلب"
        verbose_name_plural = "الحجوزات والطلبات"
        constraints = [
            models.UniqueConstraint(
                fields=['business', 'booking_date', 'time_slot'],
                condition=models.Q(status__in=['pending', 'confirmed']) & ~models.Q(time_slot=''),
                name='unique_active_booking_per_slot'
            )
        ]

    def __str__(self):
        return f"طلب #{self.pk} - {self.business.name} ({self.get_status_display()})"


    class BookingItem(models.Model):
        booking = models.ForeignKey(
            'Booking',
            on_delete=models.CASCADE,
            related_name='items',
            verbose_name="الطلب أو الحجز"
     )
        item_name = models.CharField(max_length=150, verbose_name="اسم العنصر وقت الطلب")
        unit_price = models.DecimalField(
            max_digits=10,
            decimal_places=2,
            verbose_name="سعر الوحدة وقت الطلب (دج)"
        )
        quantity = models.PositiveIntegerField(default=1, verbose_name="الكمية")

        class Meta:
            verbose_name = "عنصر ضمن الطلب"
            verbose_name_plural = "عناصر الطلبات"

        def __str__(self):
            return f"{self.item_name} x {self.quantity}"

    




















