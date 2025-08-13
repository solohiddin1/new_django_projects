from .views import *
from django.urls import path

urlpatterns = [

    path('',home,name = 'home'),
    path('products/<int:pk>',products,name = 'products'),
    path('add_orders/',add_orders,name = 'add-orders')

]