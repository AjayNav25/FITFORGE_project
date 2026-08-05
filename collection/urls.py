from django.urls import path
from .views import collection_home,collection_create,collection_update,collection_delete,collection_list,collection_product_list,collection_by_name
urlpatterns =[
    path("home/",collection_home.as_view(),name="collection_home"), 
    path("create/",collection_create.as_view(),name="collection_create"),
    path("update/<int:id>/",collection_update.as_view(),name="collection_update"),
    path("delete/<int:id>/",collection_delete.as_view(),name="collection_delete"),
    path("list/",collection_list.as_view(),name="collection_list"),
    path("product-list/<int:id>/",collection_product_list.as_view(),name="collection_product_list"),
    path("<str:name>/",collection_by_name.as_view(),name="collection_by_name"),

]