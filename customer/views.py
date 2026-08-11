from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Customer
from .serializers import CustomerSerializer

from django.contrib.auth.hashers import make_password, check_password

import jwt
from Chai.settings import SECRET_KEY
from datetime import datetime, timedelta

def generate_jwt_token(customer):
    payload={
        "id":customer.id,
        "name":customer.name,
        "email":customer.emial,
        "exp":datetime.utcnow() + timedelta(days=1),
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
    return token


def verify_jwt_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def Customer_page(request):
    return render(request, 'customer.html')


def Customer_profile_page(request):
    return render(request, 'customerPage.html')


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
            hashed_password = make_password(password)
           # print(f"hashed_password: {hashed_password}")
            #print(f"serializer {serializer}")
            if(serializer.is_valid()):
                serializer.save(
                    password=hashed_password
                )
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
                stored_password = customer.password
                # print(f"password: {password}")
                # print(f"stored_password: {stored_password}")

                getpassword = check_password(password, stored_password)
                # print(f"getpassword: {getpassword}")

                if(getpassword == False):
                
                    # print(1111)
                    return Response(
                        {
                            "status": False,
                            "message": "Password Not Match"
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

                serializer = CustomerSerializer(customer)
                generated_token = generate_jwt_token(customer)
                
                return Response(
                    {
                        "status": True,
                        "message": "Login Successful",
                        "token": generated_token,
                        "id": customer.id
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

class Customer_data(APIView):
    
    def get(self,request):
        try:
            get_token = request.headers.get("Authorization")
            if not get_token:
                return Response(
                    {
                        "status": False,
                        "message": "Authorization token is missing"
                    },
                    status=status.HTTP_401_UNAUTHORIZED
                )
            payload = verify_jwt_token(get_token)
            if not payload:
                return Response(
                    {
                        "status": False,
                        "message": "Invalid or expired token"
                    },
                    status=status.HTTP_401_UNAUTHORIZED
                )

            customer = Customer.objects.get(id=payload.get("id"))
            serializer = CustomerSerializer(customer)

            return Response(
                {
                    "status": True,
                    "message": "Customer Data Retrieved Successfully",
                    "data": serializer.data
                }
            )

        except Customer.DoesNotExist:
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