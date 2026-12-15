from django.db import models
from directory.models import Business


class CatalogItem(models.Model):
    business = models.ForeignKey(
        Business,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name="المنشأة"
    )
    name = models.CharField(max_length=150, verbose_name="اسم العنصر أو الخدمة")
    description = models.TextField(blank=True, verbose_name="وصف مختصر")
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="السعر (دج)"
    )
    image = models.ImageField(
        upload_to='catalog/items/',
        null=True,
        blank=True,
        verbose_name="صورة العنصر"
    )
    is_available = models.BooleanField(default=True, verbose_name="متوفر حالياً")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "عنصر / خدمة"
        verbose_name_plural = "العناصر والخدمات"

    def __str__(self):
        return f"{self.name} - {self.price} دج ({self.business.name})"