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

    color = serializers.CharField(
        source="product.color",
        read_only=True,
        allow_null=True
    )

    size = serializers.CharField(
        source="product.size",
        read_only=True,
        allow_null=True
    )

    discount = serializers.IntegerField(
        source="product.discount",
        read_only=True
    )

    final_price = serializers.SerializerMethodField()

    image = serializers.SerializerMethodField()

    def get_final_price(self, obj):
        product = obj.product
        return product.price - (product.price * product.discount / 100)

    def get_image(self, obj):
        first_image = obj.product.images.first()
        return first_image.image.url if first_image else None

    class Meta:
        model = cartItem
        fields = [
            "id",
            "cart_id",
            "product",
            "product_name",
            "price",
            "discount",
            "final_price",
            "color",
            "size",
            "image",
            "quantity"
        ]


# class OrderSerializer(serializers.ModelSerializer):
