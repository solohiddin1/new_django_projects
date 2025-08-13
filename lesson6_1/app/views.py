from django.shortcuts import render,redirect
from .models import Product,Customer,Orders 
from .forms import OrdersForm

# Create your views here.
def home(request):
    products = Product.objects.all()
    orders = Orders.objects.all()

    context = {
        'products':products,
        'orders':orders
    }

    return render(request,'index.html',context=context)

def products(request,pk):
    products = Product.objects.all()
    orders = Orders.objects.filter(product_id = pk)


    context = {
        'products':products,
        'orders':orders
    }

    return render(request,'index.html',context=context)

def add_orders(request):
    if request.method == 'POST':
        print("--------------->",request.POST)
        form = OrdersForm(request.POST)
        if form.is_valid():
            print("--------------------------->>>>>>",form.cleaned_data)
            Orders.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = OrdersForm()
    return render(request,'add_order.html',{'form':form})