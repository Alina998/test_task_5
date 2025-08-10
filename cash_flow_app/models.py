from django.db import models
from django.utils import timezone


class Status(models.Model):
    """Модель статуса"""

    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Type(models.Model):
    """Модель типа"""

    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Category(models.Model):
    """Модель категории"""

    name = models.CharField(max_length=50)
    type = models.ForeignKey(Type, on_delete=models.CASCADE, related_name="categories")

    def __str__(self):
        return self.name


class Subcategory(models.Model):
    """Модель подкатегории"""

    name = models.CharField(max_length=50)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="subcategories"
    )

    def __str__(self):
        return self.name


class DDSRecord(models.Model):
    """Модель записи о ДДС"""

    created_at = models.DateField(default=timezone.now)
    status = models.ForeignKey(Status, on_delete=models.PROTECT)
    type = models.ForeignKey(Type, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    subcategory = models.ForeignKey(Subcategory, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    comment = models.TextField(blank=True, null=True)
