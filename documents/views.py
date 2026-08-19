from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.http import HttpResponse
from .serializers import  DocumentsSerializer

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