from django.shortcuts import render

# Create your views here.

def cart(request):
    return render(request,'cart.html')

def index(request):
    return render(request,'index.html')

def blog(request):
    return render(request,'blog.html')

def checkout(request):
    return render(request,'checkout.html')

def shop(request):
    return render(request,'shop.html')

def contact(request):
    return render(request,'contact.html')

def regular_page(request):
    return render(request,'regular-page.html')

def single_blog(request):
    return render(request,'single-blog.html')

def single_product_detail(request):
    return render(request,'single-product-details.html')
