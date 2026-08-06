from django.urls import path
from .views import cart_home,cart_create
urlpatterns =[
    path("home",cart_home.as_view(),name="cart_home"),
    path("create",cart_create.as_view(),name="cart_create"),
]
