from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Category(models.Model):
    title = models.CharField(max_length=120)

    def __str__(self):
        return self.title
    
    class Meta:
        db_table = 'category'


class Seller(models.Model):
    name = models.CharField(max_length=120)
    surname = models.CharField(max_length=120)
    address = models.CharField(max_length=120)
    phone_number = models.CharField(max_length=17)
    created_at = models.DateTimeField(auto_now_add=True)
    email = models.EmailField()

    def __str__(self):
        return self.name


class Product(models.Model):
    title = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=12,decimal_places=2)
    category = models.ForeignKey(Category,on_delete=models.SET_NULL,null=True)
    seller = models.ForeignKey(Seller,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='images/',blank=True,null=True,default='default/default_product.png')

    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at',]
        db_table = 'products'


class Comment(models.Model):
    pos_text = models.TextField()
    neg_text = models.TextField()
    rate = models.FloatField(choices=[(i,i) for i in range(1,11)],default=5)
    image = models.ImageField(upload_to='images/',blank=True,null=True)
    commenter = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.pos_text[:15]
    
    class Meta:
        ordering = ['-created_at',]
        db_table = 'comments'


class Liked(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)

    def __str__(self):
        return self.product.title
    
    class Meta:
        db_table = 'liked'


class Cart(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)

    class Meta:
        db_table = 'cart'