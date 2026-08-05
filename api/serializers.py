from rest_framework import serializers
from .models import Product, ProductImage, ProductCollection

class ProductCollectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCollection
        fields = [
            'id',
            'product',
            'collection'
        ]

class ProductImageSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductImage
        fields = [
            'id',
            'image',
            'is_primary'
        ]


class ProductSerializer(serializers.ModelSerializer):

    images = ProductImageSerializer(
        many=True,
        read_only=True
    )

    collections = ProductCollectionSerializer(
        many=True,
        read_only=True
    )
    final_price = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'price',
            'final_price',
            'quantity',
            'description',
            'sku',
            'discount',
            'color',
            'size',
            'gender',
            'is_active',
            'created_at',
            'updated_at',
            'images',
            'collections',
        ]

    def get_final_price(self, obj):
        return obj.price - (obj.price * obj.discount / 100)