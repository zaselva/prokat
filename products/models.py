from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Категория аты")
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Категориялар"

class Product(models.Model):
    vendor = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Ээси")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    title = models.CharField(max_length=200, verbose_name="Аталышы")
    description = models.TextField(verbose_name="Сүрөттөмөсү")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Баасы")
    image = models.ImageField(upload_to='products/', verbose_name="Сүрөтү")
    city = models.CharField(max_length=100, default="Бишкек", verbose_name="Шаар")
    is_available = models.BooleanField(default=True, verbose_name="Бошпу?")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = "Товарлар"