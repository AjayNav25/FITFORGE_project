from rest_framework import serializers
from .models import Cart , cartItem

class CartSerializer(serializers.ModelSerializer):

    class Meta:
        model = Cart
        fields = "__all__"


class cartItemSerializer(serializers.ModelSerializer):

    product_name = serializers.CharField(
        source="product.name",
        read_only=True
    )

    price = serializers.DecimalField(
        source="product.price",
        max_digits=10,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = cartItem  
        fields = [
            "id",
            "product",
            "product_name",
            "price",
            "quantity"
        ]