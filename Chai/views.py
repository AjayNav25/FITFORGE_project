
from django.shortcuts import render
from api.models import Product
from collection.models import collection


def home(request):
    new_arrivals = collection.objects.filter(name="new-arrivals").first()

    products = Product.objects.prefetch_related('images')
    if new_arrivals:
        products = products.filter(collections__collection=new_arrivals)

    for product in products:
         product.final_price = product.price - (product.price * product.discount / 100)

    return render(
        request,
        'home.html',
        {
            'products': products,
            'new_arrivals': new_arrivals
        }
    )

# def home(request):
#     return render(request, 'home.html')


def search_page(request):
    query = request.GET.get('q', '').strip()

    return render(
        request,
        'searchPage.html',
        {
            'query': query
        }
    )