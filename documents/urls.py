from django.urls import path
from  .views import Document_Home,CreateDocument

urlpatterns = [
    path("home",Document_Home.as_view(),name="Document_Home"),
    path("upload/", CreateDocument.as_view(), name="document-upload"),
]