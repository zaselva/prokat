from django.db import models
from django.contrib.auth.models import User
from products.models import Product

class Booking(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Товар")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Кардар")
    start_date = models.DateField(verbose_name="Башталыш күнү")
    end_date = models.DateField(verbose_name="Аякташ күнү")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.title}"