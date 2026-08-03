
from django.shortcuts import render
from api.models import Product


def home(request):
    products = Product.objects.prefetch_related('images').all()

    for product in products:
         product.final_price = product.price - (product.price * product.discount / 100)

    return render(
        request,
        'home.html',
        {
            'products': products
        }
    )

# def home(request):
#     return render(request, 'home.html')