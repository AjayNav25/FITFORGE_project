from django.shortcuts import render

from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from customer.models import Customer
from .serializers import cartItemSerializer
from .models import Cart,cartItem
class cart_home(APIView):
    def get(self,request):
        try:
            return Response(
                {
                    "status":True,
                    "message":"Welcome in Cart "
                },status=status.HTTP_200_OK
            )

        except:
            return Response(
                {
                    "status":False,
                    "message":"Internal Server error"
                },status = status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class cart_create(APIView):
    def post(self,request):

        try:
            
            user_id = request.data["user"]
            serializer = cartItemSerializer(data=request.data)
            
            if serializer.is_valid():

                user = Customer.objects.get(id=user_id)
                print(user)

                #get_cart = Cart.objects.get(user_id= user_id)

                get_cart = Cart.objects.filter(user_id= user_id).first()


                print(f"Cart data {get_cart}")
                # Cart.objects.create(user=user)

                data = {
                    "id": user.id,
                    "name": user.name,
                    "email": user.emial, 
                    "phone": user.phone
                }
                return Response(

                {
                    "status":True,
                    "message":"Success fully",
                    "data":data
                }
            )
            return Response({
                "status": False,
                "message": "Product not created",
                "errors": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        
        except Customer.DoesNotExist:
            return Response(
                {
                    "status": False,
                    "message": "User does not exist"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        except Exception as e:
            return Response(
                {
                    "status":False,
                    "message":"Internal Server error",
                    "error":str(e)
                },status= status.HTTP_500_INTERNAL_SERVER_ERROR
            )


# class cart_delete(APIView):
#     def delete(self,request):