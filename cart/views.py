from django.shortcuts import render

from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status , generics
from customer.models import Customer
from api.models import Product
from api.serializers import ProductSerializer
from .serializers import cartItemSerializer,CartSerializer
from .models import Cart,cartItem
import requests

from django.conf import settings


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
            product_id = request.data["product"]
            quantity = request.data["qty"]
            serializer = cartItemSerializer(data=request.data)
            
            if serializer.is_valid():

                user = Customer.objects.get(id=user_id)
                print(user)

                #get_cart = Cart.objects.get(user_id= user_id)

                get_cart = Cart.objects.filter(user_id= user_id).first()
                if get_cart:
                    print(f"Cart data {get_cart}")
                else:
                    get_cart = Cart.objects.create(user=user)
                    print(f"New Cart created: {get_cart}")
                
                product = Product.objects.get(id=product_id)
                print(f"Product get...{product}")
                cart_item = cartItem.objects.filter(
                    cart=get_cart,
                    product=product
                ).first()

                if cart_item:
                    cart_item.quantity += int(quantity)
                    cart_item.save()

                    message = "Product quantity updated"
                else:
                   
                    cart_item = cartItem.objects.create(
                        cart=get_cart,
                        product=product,
                        quantity=quantity
                    )

                    message = "Product added to cart"
               
                # Cart.objects.create(user=user)
                data = {
                    "id": user.id,
                    "name": user.name,
                    "email": user.emial,
                    "phone": user.phone,
                    "cart_id": get_cart.id,
                    "product_id": product.id,
                    "quantity": cart_item.quantity
                }

                return Response(

                {
                    "status":True,
                    "message":message,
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

        except Product.DoesNotExist:
            return Response({
                "status": False,
                "message": "Product does not exist"
            }, status=status.HTTP_404_NOT_FOUND)

        except Exception as e:
            return Response(
                {
                    "status":False,
                    "message":"Internal Server error",
                    "error":str(e)
                },status= status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class cart_delete(APIView):
    def delete(self,request,pk):
        try:
            cart = Cart.objects.filter(user_id = pk).first()
            print(f"Cart data {cart}")
           
            if not cart:
                return Response(
                    {
                        "status":False,
                        "message":"Cart Does not exist"
                    },status=status.HTTP_404_NOT_FOUND
                ) 
            
            cart.delete()
            return Response(
                {
                    "status":True,
                    "message":"Delete successfully"
                },status=status.HTTP_200_OK
            )
            
        except Exception as e:
            return Response(
                {
                    "status":False,
                    "message":"Internal Server error",
                    "error":str(e)
                },status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class cart_get(APIView):
    def get(self,request,pk):
        try:
            cart = Cart.objects.filter(user_id=pk).first()

            if not cart:
                return Response(
                    {
                        "status": False,
                        "message": "Cart not found"
                    },
                    status=status.HTTP_404_NOT_FOUND
                )
            print(f"Cart data....{cart.id}")
            data = {
                "id" :cart.id,
               
            }
           
            cart_item = cartItem.objects.filter(cart_id=cart.id)

            print(f"Cart Item data: {cart_item}")

            serializer = cartItemSerializer(
                cart_item,
                many=True
            )
            

            return Response(
                {
                    "status":True,
                    "message":"Data Get Successfully",
                    "data":serializer.data
                }
            )

        except Exception as e:
            return Response(
                {
                    "status":False,
                    "message":"Internal Server Error",
                    "error":str(e)
                },status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class delete_cart_item(APIView):
    def delete(self,request,pk):
        try:
            cart_item = cartItem.objects.filter(pk=pk).first()

            if not cart_item:
                return Response(
                    {
                        "status":False,
                        "message":"Cart item not found",
                    },status=status.HTTP_404_NOT_FOUND
                )

            cart_item.delete()

            return Response(
                {
                    "status":True,
                    "message":"Cart item deleted successfully"
                },status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {
                    "status":False,
                    "message":"Internal Server Error",
                    "error":str(e)
                },status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    
    
    
    
# generics   API

class ProductDetails(generics.GenericAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    def get(self,request):
        product = self.get_queryset()
        serializer = self.get_serializer(product,many=True)
        
        return Response(serializer.data)
    
    
    



class CancelOrderView(APIView):

    def post(self, request):

        order_id = request.data.get("order_id")

        if not order_id:
            return Response(
                {
                    "success": False,
                    "message": "order_id is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        shopify_order_id = f"gid://shopify/Order/{order_id}"

        query = """
        mutation OrderCancel(
            $orderId: ID!
            $restock: Boolean!
            $reason: OrderCancelReason!
        ) {
            orderCancel(
                orderId: $orderId
                restock: $restock
                reason: $reason
            ) {
                job {
                    id
                    done
                }

                orderCancelUserErrors {
                    field
                    message
                    code
                }
            }
        }
        """

        variables = {
            "orderId": shopify_order_id,
            "restock": True,
            "reason": "CUSTOMER"
        }

        payload = {
            "query": query,
            "variables": variables
        }

        headers = {
            "X-Shopify-Access-Token": settings.SHOPIFY_ACCESS_TOKEN,
            "Content-Type": "application/json"
        }

        shopify_url = (
            f"{settings.SHOPIFY_STORE_URL}/"
            f"admin/api/{settings.SHOPIFY_API_VERSION}/graphql.json"
        )

        try:

            response = requests.post(
                shopify_url,
                json=payload,
                headers=headers,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            # GraphQL errors
            if data.get("errors"):
                return Response(
                    {
                        "success": False,
                        "message": "Shopify GraphQL error",
                        "errors": data["errors"]
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            result = data.get("data", {}).get("orderCancel")

            if not result:
                return Response(
                    {
                        "success": False,
                        "message": "Invalid Shopify response"
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Shopify mutation errors
            errors = result.get("orderCancelUserErrors", [])

            if errors:
                return Response(
                    {
                        "success": False,
                        "message": "Order cancellation failed",
                        "errors": errors
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            return Response(
                {
                    "success": True,
                    "message": "Order cancelled successfully",
                    "job": result.get("job")
                },
                status=status.HTTP_200_OK
            )

        except requests.exceptions.Timeout:

            return Response(
                {
                    "success": False,
                    "message": "Shopify API request timed out"
                },
                status=status.HTTP_504_GATEWAY_TIMEOUT
            )

        except requests.exceptions.RequestException as e:

            return Response(
                {
                    "success": False,
                    "message": "Shopify API request failed",
                    "error": str(e)
                },
                status=status.HTTP_502_BAD_GATEWAY
            )