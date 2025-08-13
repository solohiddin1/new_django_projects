from django.db import models


class Laptop(models.Model):
    name = models.CharField(max_length=255)
    brand = models.CharField(max_length=100)
    processor = models.CharField(max_length=100)
    storage_size = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=5)
    year = models.PositiveIntegerField(blank=True, null=True)

    def __str__(self):
        return self.name