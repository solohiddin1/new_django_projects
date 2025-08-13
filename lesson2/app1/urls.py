from .views import country
from django.urls import path

urlpatterns = [
    path('',country,name='country')
]