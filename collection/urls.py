from django.urls import path
from .views import collection_home,collection_create
urlpatterns =[
    path("home/",collection_home.as_view(),name="collection_home"), 
    path("create/",collection_create.as_view(),name="collection_create"),
]