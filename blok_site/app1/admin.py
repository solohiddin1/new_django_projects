from django.contrib import admin
from .models import Product, Cart, Category, Liked, Seller, Comment
# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    list_display = ['title','category','seller']
    list_filter = ['category','seller']
    search_fields = ['title__icontains' , ]

admin.site.register(Product,ProductAdmin)
admin.site.register(Seller)
admin.site.register(Cart)
admin.site.register(Liked)
admin.site.register(Comment)
admin.site.register(Category)