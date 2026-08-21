from django.urls import path
from  .views import Document_Home,CreateDocument,DocumentUploadView

urlpatterns = [
    path("home",Document_Home.as_view(),name="Document_Home"),
    path("upload/", CreateDocument.as_view(), name="document-upload"),
    path("documents/upload/",DocumentUploadView.as_view(),name="DocumentUploadView"),
]