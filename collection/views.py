from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import collection
from .serializers import collectionSerializer
from api.serializers import ProductSerializer
from api.models import Product,ProductCollection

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

class collection_update(APIView):
    def put(self,request,id):
        try:
            collection_data = collection.objects.get(id=id)
            serializer = collectionSerializer(collection_data,data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    "status":True,
                    "message":"collection updated successfully",
                    "data":serializer.data
                },status=status.HTTP_200_OK
                )
            else:
                return Response({
                    "status":False,
                    "message":"Invalid data",
                    "errors":serializer.errors
                },status=status.HTTP_400_BAD_REQUEST
                )       

        except:
            return Response(
                {
                    "status":False,
                    "message":"Internal server error",
                },status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class collection_delete(APIView):
    def delete(self,request,id):
        try:
            collection_data = collection.objects.get(id=id)
            collection_data.delete()
            return Response(
                {
                    "status":True,
                    "message":"collection deleted successfully",
                },status=status.HTTP_200_OK
            )   
        except collection.DoesNotExist:
            return Response(
                {
                    "status":False,
                    "message":"collection not found",
                },status=status.HTTP_404_NOT_FOUND
            )
        except:
            return Response(
                {
                    "status":False,
                    "message":"Internal server error",
                },status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class collection_list(APIView):
    def get(self,request):
        try:
            collection_data = collection.objects.all()
            serializer = collectionSerializer(collection_data,many=True)
            return Response(
                {
                    "status":True,
                    "message":"collection list fetched successfully",
                    "data":serializer.data
                },status=status.HTTP_200_OK
            )
        except collection.DoesNotExist:
            return Response(
                {
                    "status":False,
                    "message":"collection not found",
                },status=status.HTTP_404_NOT_FOUND
            )
        except:
            return Response(
                {
                    "status":False,
                    "message":"Internal server error",
                },status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class collection_product_list(APIView):
    def get(self,request,id):
        try:
            collection_obj = collection.objects.get(id=id)
            serializer = collectionSerializer(collection_obj)
            collection_id = serializer.data["id"]

            product_collections = ProductCollection.objects.filter(
                collection_id=collection_id
            )

            product_ids = []

            for item in product_collections:
                product_ids.append(item.product)
            #print(f"Product IDs: {product_ids}")
            products_serializer = ProductSerializer(product_ids, many=True)

            return Response({
                "status": True,
                "message": "Collection product list fetched successfully",
                "collection": serializer.data,
                "products": products_serializer.data
            }, status=status.HTTP_200_OK)       
            
        except collection.DoesNotExist:
            return Response(
                {
                    "status":False,
                    "message":"collection not found",
                },status=status.HTTP_404_NOT_FOUND
            )

        except Exception as e:
            return Response(
                {
                  "status":False,
                   "message":"Internal server error",
                   "error":str(e)
                },status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class collection_by_name(APIView):
    def get(self,request,name):
        try:
            collection_obj = collection.objects.get(name=name)
            serializer = collectionSerializer(collection_obj)
            product_collections = ProductCollection.objects.filter(
                collection=collection_obj
            )
            products = []

            for item in product_collections:
                products.append(item.product)

            product_serializer = ProductSerializer(products, many=True)
            #print(product_serializer.data)
            return render(request, "collection.html", {
            "collection": serializer.data,
            "products": product_serializer.data
        })
        except collection.DoesNotExist:
            # return Response(
            #     {
            #         "status":False,
            #         "message":"collection not found",
            #     },status=status.HTTP_404_NOT_FOUND
            # )
            return render(request, "collection.html", {
                "error": "Collection not found"
            },status=status.HTTP_404_NOT_FOUND
            )
        except:
            return Response(
                {
                    "status":False,
                    "message":"Internal server error",
                },status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )