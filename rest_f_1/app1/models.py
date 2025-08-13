from django.db import models

# Create your models here.

class Cars(models.Model):
    title = models.CharField(max_length=24)
    price = models.DecimalField(max_digits=10,decimal_places=2,blank=True,null=True,default=0)