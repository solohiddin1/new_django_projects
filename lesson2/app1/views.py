from django.shortcuts import render
from .models import Country,Region
# Create your views here.

def country(request):
    country = Country.objects.all()
    region = Region.objects.all()
    context = {
        'country': country,
        'region': region,
    }
    return render(request,'index.html',context=context)