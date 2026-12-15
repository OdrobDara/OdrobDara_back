from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    class Role(models.TextChoices):
        CUSTOMER = 'customer', 'زبون'
        PROVIDER = 'provider', 'صاحب نشاط / خدمة'
        ADMIN = 'admin', 'إدارة المنصة'

    role = models.CharField(
        max_length=30,
        choices=Role.choices,
        default=Role.CUSTOMER,
        verbose_name="نوع الحساب"
    )
    phone = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True,
        verbose_name="رقم الهاتف"
    )
    is_phone_verified = models.BooleanField(default=False, verbose_name="تم التحقق من الهاتف")
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    