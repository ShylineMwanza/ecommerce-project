from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product, Order

def home(request):
    return render(request, 'home.html')

def products(request):
    items = Product.objects.all()
    return render(request, 'products.html', {'items': items})

def order(request):
    items = Product.objects.all()
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        customer_name = request.POST.get('customer_name')
        customer_email = request.POST.get('customer_email')
        quantity = request.POST.get('quantity', 1)

        if not product_id or not customer_name or not customer_email:
            messages.error(request, 'Please fill in all required fields before placing your order.')
            return redirect('order')

        try:
            quantity = int(quantity)
            if quantity < 1:
                raise ValueError('Quantity must be at least 1')
            product = get_object_or_404(Product, id=product_id)
        except (ValueError, Product.DoesNotExist):
            messages.error(request, 'Invalid product or quantity. Please try again.')
            return redirect('order')

        Order.objects.create(
            customer_name=customer_name,
            customer_email=customer_email,
            product=product,
            quantity=quantity,
        )
        messages.success(request, f'Your order for {product.name} has been placed successfully!')
        return redirect('order')

    return render(request, 'order.html', {'items': items})

def cart(request):
    return render(request, 'cart.html')

def contact(request):
    return render(request, 'contact.html')