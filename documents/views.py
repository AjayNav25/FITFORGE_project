
import os
import zipfile

from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response

from django.core.files.base import ContentFile
from django.core.files.storage import default_storage

from rest_framework import status, generics, mixins

from django.http import HttpResponse
from .models import DocumentLibrary, DocumentInformation
from .serializers import (
    DocumentsSerializer,
    DocumentZipUploadSerializer,
    DocumentLibrarySerializer,
    DocumentInformationSerializer,
)

class Document_Home(APIView):
    def get(self,request):
        try:
            return Response(
                {
                    "status":True,
                    "message":"Welcome in Document "
                },
                status = status.HTTP_200_OK
            )

        except:
            return Response(
                {
                    "status":False,
                    "message":"Internal Server error"
                },status = status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class CreateDocument(APIView):
    def post(self,request):
        try:

            print("Data:", request.data)
            print("File:", request.FILES)

            serializer = DocumentsSerializer(data=request.data)

            if serializer.is_valid():

                serializer.save()
                return Response(
                    {
                        
                        "status": True,
                        "message": "Document uploaded successfully",
                        "data": serializer.data
                    },status=status.HTTP_200_OK
                )

            return Response(
                {
                    "status": False,
                    "message": "Validation error",
                    "errors": serializer.errors
                },
                status=status.HTTP_400_BAD_REQUEST
            )
        
        except Exception as e:
            return Response(
                {
                    "status":False,
                    "message":"Internal Server error",
                    "error":str(e)

                },status = status.HTTP_500_INTERNAL_SERVER_ERROR
            )
            
            
class DocumentUploadView(generics.GenericAPIView):
    serializer_class = DocumentZipUploadSerializer
    
    def post(self, request, *args, **kwargs):

        try:
            serializer = self.get_serializer(data=request.data)

            if not serializer.is_valid():
                print("VALIDATION ERROR:", serializer.errors)

                return Response(
                    {
                        "success": False,
                        "errors": serializer.errors,
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            
            zip_file = serializer.validated_data["zip_file"]
            with zipfile.ZipFile(zip_file) as z:
                print(z.namelist())
   
            print("VALID DATA:", zip_file)
            return Response(
                {
                    "success": True,
                    "message": "Successfully done"
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            print("ERROR:", repr(e))

            return Response(
                {
                    "success": False,
                    "message": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
