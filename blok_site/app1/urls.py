from django.urls import path
from .views import index, blog, single_product_detail, single_blog, regular_page, contact, shop, checkout, cart

urlpatterns = [
    path('', index, name='index'),
    path('blog/', blog, name='blog'),
    path('checkout/', checkout, name='checkout'),
    path('shop/', shop, name='shop'),
    path('single-product-details/', single_product_detail, name='single-product-detail'),
    path('single-blog/', single_blog, name='single-blog'),
    path('regular-page/', regular_page, name='regular-page'),
    path('contact/', contact, name='contact'),
    path('cart/',cart,name='cart')
]