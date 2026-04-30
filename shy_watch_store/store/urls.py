from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('products/', views.products, name='products'),
    path('order/', views.order, name='order'),
    path('cart/', views.cart, name='cart'),
    path('contact/', views.contact, name='contact'),
]