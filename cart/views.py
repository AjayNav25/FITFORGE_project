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
from django.core.mail import EmailMessage
from django.conf import settings
from requests_oauthlib import OAuth1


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
    
    
    



# class CancelOrderView(APIView):

#     def post(self, request):

#         order_id = request.data.get("order_id")

#         if not order_id:
#             return Response(
#                 {
#                     "success": False,
#                     "message": "order_id is required"
#                 },
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         shopify_order_id = f"gid://shopify/Order/{order_id}"

#         query = """
#         mutation OrderCancel(
#             $orderId: ID!
#             $restock: Boolean!
#             $reason: OrderCancelReason!
#         ) {
#             orderCancel(
#                 orderId: $orderId
#                 restock: $restock
#                 reason: $reason
#             ) {
#                 job {
#                     id
#                     done
#                 }

#                 orderCancelUserErrors {
#                     field
#                     message
#                     code
#                 }
#             }
#         }
#         """

#         variables = {
#             "orderId": shopify_order_id,
#             "restock": True,
#             "reason": "CUSTOMER"
#         }

#         payload = {
#             "query": query,
#             "variables": variables
#         }

#         headers = {
#             "X-Shopify-Access-Token": settings.SHOPIFY_ACCESS_TOKEN,
#             "Content-Type": "application/json"
#         }

#         shopify_url = (
#             f"{settings.SHOPIFY_STORE_URL}/"
#             f"admin/api/{settings.SHOPIFY_API_VERSION}/graphql.json"
#         )

#         try:

#             response = requests.post(
#                 shopify_url,
#                 json=payload,
#                 headers=headers,
#                 timeout=30
#             )

#             response.raise_for_status()

#             data = response.json()

#             # GraphQL errors
#             if data.get("errors"):
#                 return Response(
#                     {
#                         "success": False,
#                         "message": "Shopify GraphQL error",
#                         "errors": data["errors"]
#                     },
#                     status=status.HTTP_400_BAD_REQUEST
#                 )

#             result = data.get("data", {}).get("orderCancel")

#             if not result:
#                 return Response(
#                     {
#                         "success": False,
#                         "message": "Invalid Shopify response"
#                     },
#                     status=status.HTTP_400_BAD_REQUEST
#                 )

#             # Shopify mutation errors
#             errors = result.get("orderCancelUserErrors", [])

#             if errors:
#                 return Response(
#                     {
#                         "success": False,
#                         "message": "Order cancellation failed",
#                         "errors": errors
#                     },
#                     status=status.HTTP_400_BAD_REQUEST
#                 )

#             return Response(
#                 {
#                     "success": True,
#                     "message": "Order cancelled successfully",
#                     "job": result.get("job")
#                 },
#                 status=status.HTTP_200_OK
#             )

#         except requests.exceptions.Timeout:

#             return Response(
#                 {
#                     "success": False,
#                     "message": "Shopify API request timed out"
#                 },
#                 status=status.HTTP_504_GATEWAY_TIMEOUT
#             )

#         except requests.exceptions.RequestException as e:

#             return Response(
#                 {
#                     "success": False,
#                     "message": "Shopify API request failed",
#                     "error": str(e)
#                 },
#                 status=status.HTTP_502_BAD_GATEWAY
#             )
            
            
            
            
            
            
            
            
            
def shopify_graphql_request(query, variables):
    
    shopify_url = (
        f"{settings.SHOPIFY_STORE_URL}/"
        f"admin/api/{settings.SHOPIFY_API_VERSION}/graphql.json"
    )

    headers = {
        "X-Shopify-Access-Token": settings.SHOPIFY_ACCESS_TOKEN,
        "Content-Type": "application/json",
    }

    payload = {
        "query": query,
        "variables": variables,
    }

    response = requests.post(
        shopify_url,
        json=payload,
        headers=headers,
        timeout=30,
    )
    # print("STATUS:", response.status_code)
    # print("SHOPIFY RESPONSE:", response.text)
    
    response.raise_for_status()

    data = response.json()

    if data.get("errors"):
        raise Exception(data["errors"])

    return data          
            
            
            
            
            
def get_shopify_order(order_id):
    

    query = """
    query GetOrder($orderId: ID!) {

        order(id: $orderId) {

            id
            name
            displayFulfillmentStatus

        }
    }
    """

    variables = {
        "orderId": order_id
    }

    data = shopify_graphql_request(
        query,
        variables
    )

    return (
        data
        .get("data", {})
        .get("order")
    )
    
    
def get_fulfillment_orders(order_id):
    
    query = """
    query GetFulfillmentOrders($orderId: ID!) {

        order(id: $orderId) {

            id

            fulfillmentOrders(first: 50) {

                nodes {

                    id
                    status
                    requestStatus
                    supportedActions {
                             action
                    }
                }
            }
        }
    }
    """

    variables = {
        "orderId": order_id
    }

    data = shopify_graphql_request(
        query,
        variables
    )

    order = (
        data
        .get("data", {})
        .get("order")
    )

    if not order:
        return []

    return (
        order
        .get("fulfillmentOrders", {})
        .get("nodes", [])
    )
    
    
def get_outstanding_fulfillments(fulfillment_orders):
    
    outstanding = []

    for fulfillment in fulfillment_orders:

        if fulfillment.get("status") == "OPEN":

            outstanding.append(fulfillment)

    return outstanding


def cancel_fulfillment_order(fulfillment_order_id):
   
    mutation = """
    mutation FulfillmentOrderCancel($id: ID!) {

        fulfillmentOrderCancel(id: $id) {

            userErrors {
                field
                message
                
            }
        }
    }
    """

    variables = {
        "id": fulfillment_order_id
    }

    data = shopify_graphql_request(
        mutation,
        variables
    )

    result = (
        data
        .get("data", {})
        .get("fulfillmentOrderCancel")
    )

    if not result:
        return {
            "success": False,
            "message": "Invalid Shopify response"
        }

    errors = result.get("userErrors", [])

    if errors:

        return {
            "success": False,
            "errors": errors
        }

    return {
        "success": True
    }
    
    
def cancel_shopify_order(order_id):

    mutation = """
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
        "orderId": order_id,
        "restock": True,
        "reason": "CUSTOMER",
    }

    data = shopify_graphql_request(
        mutation,
        variables
    )

    result = (
        data
        .get("data", {})
        .get("orderCancel")
    )

    if not result:

        return {
            "success": False,
            "message": "Invalid Shopify response"
        }

    errors = result.get("orderCancelUserErrors", [])

    if errors:

        return {
            "success": False,
            "errors": errors
        }

    return {
        "success": True,
        "job": result.get("job")
    }
    
    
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

        shopify_order_id = (
            f"gid://shopify/Order/{order_id}"
        )

        try:

          
            # GET ORDER
            
            order = get_shopify_order(
                shopify_order_id
            )
            order_name = order.get("name")

            print(f"Order name: {order_name}")
            if not order:

                return Response(
                    {
                        "success": False,
                        "message": "Order not found"
                    },
                    status=status.HTTP_404_NOT_FOUND
                )

          
            #  GET FULFILLMENT ORDERS
            

            fulfillment_orders = get_fulfillment_orders(
                shopify_order_id
            )

            # FIND OUTSTANDING FULFILLMENTS
           

            outstanding = get_outstanding_fulfillments(
                fulfillment_orders
            )

            #  HANDLE OUTSTANDING FULFILLMENTS
          

            for fulfillment in outstanding:

                fulfillment_id = fulfillment.get("id")

                request_status = (
                    fulfillment.get("requestStatus")
                )

                
                # If fulfillment request is already submitted


                if request_status not in [
                    None,
                    "UNSUBMITTED"
                ]:
                    send_cancellation_failed_email(
                        order_id=order_id,
                        order_name=order_name,
                        errors=cancel_result.get("errors")
                    )

                    return Response(
                        {
                            "success": False,
                            "message": (
                                "Order cannot be cancelled because "
                                "fulfillment has already been requested."
                            ),
                            "fulfillment": fulfillment
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

             
                # Cancel fulfillment
               

                fulfillment_result = cancel_fulfillment_order(
                    fulfillment_id
                )

                if not fulfillment_result["success"]:

                    return Response(
                        {
                            "success": False,
                            "message": (
                                "Failed to cancel fulfillment"
                            ),
                            "errors": fulfillment_result.get(
                                "errors"
                            )
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

          
            #  CANCEL ORDER
    

            cancel_result = cancel_shopify_order(
                shopify_order_id
            )

            if not cancel_result["success"]:
                send_cancellation_failed_email(
                                        order_id=order_id,
                                        order_name=order_name,
                                        errors=cancel_result.get("errors")
                                    )

                return Response(
                    {
                        "success": False,
                        "message": "Order cancellation failed",
                        "errors": cancel_result.get("errors")
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

   
            return Response(
                {
                    "success": True,
                    "message": "Order cancelled successfully",
                    "order_id": order_id,
                    "job": cancel_result.get("job")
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

        except Exception as e:

            return Response(
                {
                    "success": False,
                    "message": "Unexpected error",
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
            



# class SendEmailAPIView(APIView):

#     def post(self, request):

#         email = EmailMessage(
#             subject="Test Email",
#             body="This is a test email from Sacvin Order.",
#             from_email="ajay.bind@navsoft.in",
#             to=["purnima.mandal@navsoft.in"],
#         )

#         email.send()

#         return Response({
#             "success": True,
#             "message": "Email sent successfully"
#         })



def send_cancellation_failed_email(order_id,order_name,errors):
    
    email = EmailMessage(
            subject="Test Email",
            body=f"""
                    Order cancellation failed.
                    Order ID: {order_id}
                    Order Name: {order_name}
                    Error:{errors}
                    """,
            from_email="ajay.bind@navsoft.in",
            to=["purnima.mandal@navsoft.in"],
        )
    email.send(fail_silently=False)
    
    








            # signature_method = netsuites_lead_credential.config.signature_method
            # NETSUITE_DEPLOY = netsuites_lead_credential.deploy
            # NETSUITE_ACCOUNT_ID = netsuites_lead_credential.config.account_id
            # NETSUITE_CONSUMER_KEY = netsuites_lead_credential.config.consumer_key
            # NETSUITE_CONSUMER_SECRET = netsuites_lead_credential.config.consumer_secret
            # NETSUITE_TOKEN_ID = netsuites_lead_credential.config.token_id
            # NETSUITE_TOKEN_SECRET = netsuites_lead_credential.config.token_secret
            # NETSUITE_SCRIPT_ID = netsuites_lead_credential.script_id_value
            # NETSUITE_HOST_URL = netsuites_lead_credential.config.host_url
            
            # auth = OAuth1(
            #     resource_owner_key=NETSUITE_TOKEN_ID,
            #     resource_owner_secret=NETSUITE_TOKEN_SECRET,
            #     realm=NETSUITE_ACCOUNT_ID,
            #     client_key=NETSUITE_CONSUMER_KEY,
            #     client_secret=NETSUITE_CONSUMER_SECRET,
            #     signature_method=signature_method
            # )

            # NETSUITE_LEAD_URL = (
            #     f"https://{NETSUITE_HOST_URL}.restlets.api.netsuite.com"
            #     f"/app/site/hosting/restlet.nl"
            #     f"?script={NETSUITE_SCRIPT_ID}&deploy={NETSUITE_DEPLOY}"
            # )

            # netsuite_leads_response = requests.post(
            #     NETSUITE_LEAD_URL,
            #     auth=auth,
            #     json=data,
            #     headers=headers,
            #     timeout=60
            # )

            # lead_log_data["payload"] =  json.dumps(data, indent=2, default=str)
            # netsuite_leads_response = netsuite_leads_response.json()
            
class NetSuitOrder(APIView):
    def post(self,request):
        
        data = request.data
        if not data:
            return Response(
                {
                    "status":False,
                    "message":"Order Id is requried"
                },status=status.HTTP_400_BAD_REQUEST
            )
            
        signature_method = "HMAC-SHA256"
        NETSUITE_DEPLOY = 1
        NETSUITE_ACCOUNT_ID = "1046790_SB1"
        NETSUITE_CONSUMER_KEY = "e188d206a31e8dc16e30acadf7f472a6005d63bb9ae6e26726c3eb1c95f9f139"
        NETSUITE_CONSUMER_SECRET = "d8ea73e488cdd2b4199a06b8983d934c4578fb3e4a2623b0cff178d245ec836f"
        NETSUITE_TOKEN_ID = "0a9be41698a243d6569a28a9517bb29d7c136597ab57440326b426dbc0cc8905"
        NETSUITE_TOKEN_SECRET = "42aab4fd45bfafadfbfbd4e9746e43ea8b53eab9d9c073dbce30b92445d5fd5a"
        NETSUITE_SCRIPT_ID = "3691"
        NETSUITE_HOST_URL = "1046790-sb1"
        
        auth = OAuth1(
            resource_owner_key=NETSUITE_TOKEN_ID,
            resource_owner_secret=NETSUITE_TOKEN_SECRET,
            realm=NETSUITE_ACCOUNT_ID,
            client_key=NETSUITE_CONSUMER_KEY,
            client_secret=NETSUITE_CONSUMER_SECRET,
            signature_method=signature_method
        )
        NETSUITE_LEAD_URL = (
            f"https://{NETSUITE_HOST_URL}.restlets.api.netsuite.com"
            f"/app/site/hosting/restlet.nl"
            f"?script={NETSUITE_SCRIPT_ID}&deploy={NETSUITE_DEPLOY}"
        )
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        
        try:

            response = requests.post(
                        NETSUITE_LEAD_URL,
                        auth=auth,
                        json=data,
                        headers=headers,
                        timeout=60
                    )
                    
            # print(f'data {response.data}')
            # print("Status Code:", response.status_code)
            # print("Response Data:", response.json())
            try:
                netsuite_response = response.json()
            except ValueError:
                 netsuite_response = response.text
            return Response(
                            {
                                "status": True,
                                "message": f"Order id is {data}",
                                "netsuitestatus": response.status_code,
                                "netsuiteresponse": netsuite_response
                            },
                            status=status.HTTP_200_OK
                        )

        except requests.exceptions.RequestException as e:

            return Response(
                {
                    "success": False,
                    "message": "NetSuite API request failed",
                    "error": str(e),
                },
                status=status.HTTP_502_BAD_GATEWAY,
            )
        
        
        
        
