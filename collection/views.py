from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import collection
from .serializers import collectionSerializer



class collection_home(APIView):
    def get(self,request):
        try:
            return Response({
                "status":True,
                "message":"Welcome in collection Home",
            },status=status.HTTP_200_OK
            )
        except:
            return Response({
                "status":False,
                "message":"Internal server error",
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class collection_create(APIView):
    def post(self,request):
        try:
            data = request.data
            serializer = collectionSerializer(data=data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    "status":True,
                    "message":"collection created successfully",
                    "data":serializer.data
                },status=status.HTTP_201_CREATED
                )
            else:
                return Response({
                    "status":False,
                    "message":"Invalid data",
                    "errors":serializer.errors
                },status=status.HTTP_400_BAD_REQUEST
                )
        
        except:
            return Response({
                "status":False,
                "message":"Internal server error",
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )