from django.urls import path
from .views import Product_create,Product_getall,Product_update,Product_delete,Product_get

urlpatterns = [
    path('products/create/', Product_create),
    path('products/getall/',Product_getall),
    path('products/update/',Product_update),
    path('products/delete/<int:pk>',Product_delete),
    # path('products/get/<int:pk>',Product_get),
    path("product/<int:pk>/", Product_get, name="Product_get")
]


