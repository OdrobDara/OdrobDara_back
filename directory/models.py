from django.db import models
from django.conf import settings

class Wilaya(models.Model):
    code = models.PositiveSmallIntegerField(unique=True, verbose_name="رقم الولاية")
    name_ar = models.CharField(max_length=100, verbose_name="الاسم بالعربية")
    name_fr = models.CharField(max_length=100, verbose_name="الاسم بالفرنسية")

    class Meta:
        ordering = ['code']
        verbose_name = "ولاية"
        verbose_name_plural = "الولايات"

    def __str__(self):
        return f"{self.code:02d} - {self.name_ar}"

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="اسم المجال")
    slug = models.SlugField(max_length=120, unique=True, verbose_name="الرابط المختصر")
    icon = models.CharField(max_length=50, blank=True, verbose_name="أيقونة المجال")
    description = models.TextField(blank=True, verbose_name="وصف المجال")
    is_active = models.BooleanField(default=True, verbose_name="مفعل")

    class Meta:
        verbose_name = "مجال / قسم"
        verbose_name_plural = "المجالات والأقسام"

    def __str__(self):
        return self.name

class Business(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='businesses',
        verbose_name="صاحب النشاط"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='businesses',
        verbose_name="المجال"
    )
    wilaya = models.ForeignKey(
        Wilaya,
        on_delete=models.PROTECT,
        related_name='businesses',
        verbose_name="الولاية"
    )
    name = models.CharField(max_length=200, verbose_name="اسم المنشأة")
    slug = models.SlugField(max_length=220, unique=True, verbose_name="رابط الصفحة")
    description = models.TextField(verbose_name="وصف تفصيلي")
    address = models.CharField(max_length=255, verbose_name="العنوان الدقيق")
    phone = models.CharField(max_length=20, verbose_name="رقم الهاتف")
    whatsapp = models.CharField(max_length=20, blank=True, verbose_name="رقم الواتساب")
    starting_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="السعر الابتدائي (دج)"
    )
    features = models.JSONField(
        default=dict,
        blank=True,
        verbose_name="المميزات الإضافية"
    )
    cover_image = models.ImageField(
        upload_to='businesses/covers/',
        null=True,
        blank=True,
        verbose_name="صورة الغلاف"
    )
    is_verified = models.BooleanField(default=False, verbose_name="موثق من الإدارة")
    is_featured = models.BooleanField(default=False, verbose_name="إعلان مميز")
    is_active = models.BooleanField(default=True, verbose_name="نشط")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_featured', '-created_at']
        verbose_name = "منشأة / نشاط"
        verbose_name_plural = "المنشآت والأنشطة"

    def __str__(self):
        return f"{self.name} ({self.category.name} - {self.wilaya.name_ar})"
