from django.urls import path
from .views import cart_home,cart_create,cart_delete,cart_get,delete_cart_item,ProductDetails,CancelOrderView,NetSuitOrder
urlpatterns =[
    path("home",cart_home.as_view(),name="cart_home"),
    path("create",cart_create.as_view(),name="cart_create"),
    path("delete/<int:pk>",cart_delete.as_view(),name="cart_delete"),
    path("get/<int:pk>",cart_get.as_view(),name="cart_get"),
    path('item/delete/<int:pk>',delete_cart_item.as_view(),name="delete_cart_item"),
    path("product/get",ProductDetails.as_view(),name="ProductDetails"),
    path("cancel-order/",CancelOrderView.as_view(),name="CancelOrderView"),
    # path("email/send",SendEmailAPIView.as_view(),name="SendEmailAPIView"),
    path('netsuite',NetSuitOrder.as_view(),name="NetSuitOrder")
]
