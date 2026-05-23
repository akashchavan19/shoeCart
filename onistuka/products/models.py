from django.db import models

# Create your models here.

class Shoe(models.Model):
    CATEGORY_CHOICES = [
        ('Men','Men'),
        ('Women','Women'),
        ('Unisex','Unisex'),

    ]
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available_sizes = models.CharField(max_length=100)  # Comma-separated sizes
    def get_size_list(self):
        return [size.strip() for size in self.available_sizes.split(',') if size.strip()]
    image= models.ImageField(upload_to='shoes/')
    description = models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.brand} "
