from django.db import models
from products.models import Shoe

# Create your models here.
class CartItem(models.Model):
    shoe = models.ForeignKey(Shoe, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    session_key=models.CharField(max_length=40)
    def __str__(self):
        return f"{self.shoe.name} x {self.quantity}"


# accounts/models.py or cart/models.py

from django.contrib.auth.models import User
from django.db import models

class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    address_line = models.TextField()
    city = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    state = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.address_line}, {self.city} - {self.pincode}"
  