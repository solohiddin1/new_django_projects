from django.db import models
from django.utils import timezone

# Create your models here.

class abstract(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.TimeField(auto_now=True)

    class Meta:
        abstract = True


class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    quantity = models.PositiveIntegerField()
    expiration_date = models.DateTimeField()

    def __str__(self):
        return self.name    
        

class Customer(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Orders(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    required_data = models.TextField()
    shipped_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.required_data

    # @property
    # def expiration_date_order(self):
    #     return self.product.expiration_date
