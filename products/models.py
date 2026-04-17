from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255) # БАД, Косметика ж.б. [cite: 1]

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='products/') # ТЗ 5. Карточка товара [cite: 19]