from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Customer
from .serializers import CustomerSerializer

class Customer_home(APIView):
    
    def get(self,request):
        try:
            return Response({
                "status":True,
                "message":"Welcome in Customer Home",
            },status=status.HTTP_200_OK
            )
        except :
            return Response({
                "status":False,
                "message":"Internal server error",
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class Customer_create(APIView):
    
    def post(self,request):
        try:
            password = request.data.get("password")
            confirm_password = request.data.get("confirm_password")
            emial = request.data.get("emial")

            if (Customer.objects.filter(emial=emial).exists()):
                return Response(
                    {
                        "status":False,
                        "message":"Email already exists"
                    },status=status.HTTP_400_BAD_REQUEST
                )

            if(password != confirm_password):
                return Response(
                    {
                        "status": False,
                        "message": "Password and Confirm Password do not match."
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )
            
           

            serializer = CustomerSerializer(data=request.data)
           
            print(f"serializer {serializer}")
            if(serializer.is_valid()):
                serializer.save()
                print(serializer.data)
                return Response(
                    {
                        "status":True,
                        "message":"Customer create",
                        "data":serializer.data
                    },
                    status=status.HTTP_201_CREATED
                )
            print(serializer.errors)   
            return Response({
                "status":False,
                "message":"Customer not create",
                
            },
                status=status.HTTP_400_BAD_REQUEST
            )

        except Exception as e:
            return Response(
                {
                    "status": False,
                    "message": "Internal Server Error",
                    "error": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class Customer_get(APIView):

    def post(self, request):
        try:
            email = request.data.get("emial")
            password = request.data.get("password")

            if(Customer.objects.filter(emial=email).exists()):

                customer = Customer.objects.get(emial=email)
        
                if(customer.password != password):
                    print(1111)
                    return Response(
                        {
                            "status": False,
                            "message": "Password Not Match"
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

                serializer = CustomerSerializer(customer)

                return Response(
                    {
                        "status": True,
                        "message": "Login Successful",
                        "data": serializer.data
                    },
                    status=status.HTTP_200_OK
                )

            return Response(
                {
                    "status": False,
                    "message": "Customer Does Not Exist"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        except Exception as e:
            return Response(
                {
                    "status": False,
                    "message": "Internal Server Error",
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class Customer_delete(APIView):
    
    def delete(self,request,pk):
        try:

            data = Customer.objects.get(id=pk)
            data.delete()
            return Response(
                {
                    "status":True,
                    "message":"Customer Delete successfully",
                },status=status.HTTP_200_OK
            )
    
        except Customer.DoesNotExist:
            return Response(
                {
                    "status":False,
                    "message":"Customer Does Not Exits"
                },status=status.HTTP_404_NOT_FOUND
            )

        except Exception as e:
                return Response(
                    {
                        "status": False,
                        "message": "Internal Server Error",
                        "error": str(e)
                    },
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

class Customer_update(APIView):
    def put(self,request,pk):
        try:
            data = Customer.objects.get(id=pk)
            serializer = CustomerSerializer(
                data,
                data=request.data,
                partial=True
                )

            if(serializer.is_valid()):
                serializer.save()
                return Response(
                    {
                        "status":True,
                        "message":"Customer update successfully",
                        "data":serializer.data
                    },status=status.HTTP_200_OK
                )
            
            return Response(
                {
                    "status":False,
                    "errors": serializer.errors
                },status=status.HTTP_400_BAD_REQUEST
            )

        
        except Exception as e:
            return Response(
                {
                    "status":False,
                    "message": "Internal Server error",
                    "error":str(e)

                },status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )