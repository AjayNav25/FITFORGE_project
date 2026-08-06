from django.shortcuts import render , get_object_or_404

# Create your views here.

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Product,ProductImage,ProductCollection
from .serializers import ProductSerializer
from collection.models import collection


@api_view(['POST'])
def Product_create(request):

    serializer = ProductSerializer(data=request.data)

    if serializer.is_valid():

        product = serializer.save()

        # Get uploaded images (returns [] if none)
        images = request.FILES.getlist('images')

        # Save images only if they exist
        if images:
            for image in images:
                ProductImage.objects.create(
                    product=product,
                    image=image,
                )  

        collection_name = request.data.get('collection_name')
        collection_name = collection_name.lower() if collection_name else None
        print(f"Collection Name: {collection_name}")
        if collection_name:
            try:
                collection_obj = collection.objects.get(name=collection_name)
                print(f"Collection Object: {collection_obj}")
                ProductCollection.objects.create(
                    product=product,
                    collection=collection_obj
                )
            except collection.DoesNotExist:
                return Response({
                    "status": False,
                    "message": f"Collection '{collection_name}' does not exist."
                }, status=status.HTTP_400_BAD_REQUEST)
        
                  
        return Response({
            "status": True,
            "message": "Product created successfully",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)

    return Response({
        "status": False,
        "message": "Product not created",
        "errors": serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def Product_getall(request):
    try:
        products = Product.objects.all()
        print("1111")

        if(not products.exists()):
            return Response({
                "success":False,
                "message":"Not Products found"
            },
            status=status.HTTP_404_NOT_FOUND
            )
        serializer = ProductSerializer(products,many=True)
        

        return Response(
            {
                "success":True,
                "message":"Products fetched successfully",
                "data":serializer.data
            },
            status=status.HTTP_200_OK
        )
    
    except Exception as e:
        return Response(
            {
                "success":False,
                "message":"Internal server error",
                "error":str(e)
            },
            status=status.HTTP_500
        )


@api_view(['PUT'])
def Product_update(request):
    product_id = request.data.get('id')
    #print(f"Product_id {product_id}")

    if(not product_id):
        return Response(
            {
                "success":False,
                "message":"Product ID is required"
            },
            status=status.HTTP_400_BAD_REQUEST
        )
    try:
        product = Product.objects.get(id=product_id)
        print(product)
        
        serializer = ProductSerializer(
            product,
            data=request.data,
            partial=True
            )
        

        if(serializer.is_valid()):
            serializer.save()
            images = request.FILES.getlist("images")

            for image in images:
                ProductImage.objects.create(
                    product=product,
                    image=image
                )

            collection_name = request.data.get("collection_name")

            if collection_name:
                try:
                    collection_obj = collection.objects.get(
                        name=collection_name.lower()
                    )

                    ProductCollection.objects.get_or_create(
                        product=product,
                        collection=collection_obj
                    )

                except collection.DoesNotExist:
                    return Response(
                        {
                            "success": False,
                            "message": f"Collection '{collection_name}' does not exist."
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )
            return Response(
                {
                    "success":True,
                    "message":"Product Update successfully",
                    "data":serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "success": False,
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    except Product.DoesNotExist:
        return Response(
            {
                "success":False,
                "message":"Product Does not Exits"
            },
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {
                "success":True,
                "message":"Internal server Error",
                "error":str(e)
            }
        )

@api_view(['DELETE'])
def Product_delete(request,pk):
    try:
        product = Product.objects.get(id=pk)

        product.delete()
        return Response(
            {
                "sucsess":True,
                "message":"Product Delete successfully",

            },
            status=status.HTTP_200_OK
        )
    except Product.DoesNotExist:
        return Response(
            {
                "success":False,
                "message":"Product Does Not exits"
            },status=status.HTTP_404_NOT_FOUND
        )

    except Exception as e:
        return Response(
            {
                "success":False,
                "message":"Internal Server Error",
                "error":str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def Product_get(request,pk):
    try:
        product = Product.objects.get(id=pk)
        #print(product)
        product.final_price = product.price - (product.price * product.discount / 100)
        serializer = ProductSerializer(product)

        return render(request, "productPage.html", {
            "product": product
        })
    except Product.DoesNotExist:
        return Response(
            {
                "success":True,
                "message":"Product Not found"

            },status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {
                "sucess":False,
                "message":"Internal Server error",
                "error":str(e)
            },status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['GET'])
def Product_get_by_id(request,pk):
    try:
        product = Product.objects.get(id=pk)
        #print(product)
        product.final_price = product.price - (product.price * product.discount / 100)
        serializer = ProductSerializer(product)

        return Response(
            {
                "success":True,
                "message":"Product fetch successfully",
                "data":serializer.data
            }
        )
        
    except Product.DoesNotExist:
        return Response(
            {
                "success":True,
                "message":"Product Not found"

            },status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {
                "sucess":False,
                "message":"Internal Server error",
                "error":str(e)
            },status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def Product_serach(request):
    #print('0000')
    try:
        query = request.GET.get('q', '')
        #print(f"Search Query: {query}")
        products = Product.objects.filter(name__icontains=query)
        #print(f"Found {products} products matching the query.")
        for product in products:
            product.final_price = product.price - (
                product.price * product.discount / 100
            )
        serializer = ProductSerializer(products, many=True)
        #print(f"serializer product: {serializer.data}")

        return Response(
            {
                "success": True,
                "message": "Products fetched successfully",
                "total product":products.count(),
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )
    except Exception as e:
        return Response(
            {
                "success": False,
                "message": "Internal server error",
                "error": str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )



#basic API
@api_view(['GET'])
def getall(request):
    try:
        data = Product.objects.all()
        
        Show_data = []
        for d in data:
            Show_data.append({
                "id":d.id,
                "name":d.name,
                "price":d.price,
            })
        return Response(
            {
                "status":True,
                "message":"Data get",
                "data":Show_data
            }
        )

    except Exception as e:
        return Response(
            {
                "success":False,
                "message":"Internal server error",
                "error":str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

