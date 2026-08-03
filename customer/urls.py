from django.urls import path
from .views import Customer_home,Customer_create,Customer_get,Customer_delete
urlpatterns =[
    path("home/",Customer_home.as_view(),name="Customer_home"),
    path("create/",Customer_create.as_view(),name="Customer_create"),
    path("get/",Customer_get.as_view(),name="Customer_get"),
    path("delete/<int:pk>",Customer_delete.as_view(),name="Customer_delete"),
]