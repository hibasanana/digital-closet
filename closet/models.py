from django.db import models
from django.contrib.auth.models import User


class ClothingItem(models.Model):

    CATEGORY_CHOICES = [
        ('Tops', 'Tops'),
        ('Bottoms', 'Bottoms'),
        ('Dresses', 'Dresses'),
        ('Outerwear', 'Outerwear'),
        ('Shoes', 'Shoes'),
        ('Accessories', 'Accessories'),
    ]

    SEASON_CHOICES = [
        ('Summer', 'Summer'),
        ('Winter', 'Winter'),
        ('Monsoon', 'Monsoon'),
        ('All Season', 'All Season'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='clothing_items',
        null=True,
        blank=True
    )

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    color = models.CharField(max_length=50)
    brand = models.CharField(max_length=100, blank=True)
    size = models.CharField(max_length=20, blank=True)
    season = models.CharField(max_length=50)
    occasion = models.CharField(max_length=100, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    image = models.ImageField(
        upload_to='clothes/',
        blank=True,
        null=True
    )
    times_worn = models.PositiveIntegerField(default=0)
    is_favorite = models.BooleanField(default=False)
    purchase_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Outfit(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='outfits',
        null=True,
        blank=True
    )

    name = models.CharField(max_length=100)

    items = models.ManyToManyField(
        ClothingItem
    )

    occasion = models.CharField(
        max_length=100,
        blank=True
    )

    mannequin_image = models.ImageField(
        upload_to='outfits/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name