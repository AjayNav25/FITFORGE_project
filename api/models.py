from django.db import models
from collection.models import collection
# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    quantity = models.IntegerField()
    description = models.CharField(max_length=2500)
    sku = models.CharField(max_length=100, unique=True,null=True, blank=True)
    discount = models.IntegerField(default=0)
    color = models.CharField(max_length=100, blank=True, null=True)
    size = models.CharField(max_length=100, blank=True, null=True)
    gender = models.CharField(
        max_length=10,
        choices=[("men", "Men"), ("women", "Women")],
        blank=True,
        null=True,
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.name

class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="images"
    )
    image = models.ImageField(upload_to="products/")
    is_primary = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.product.name} Image"

    
class ProductCollection(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name="collections")
    collection = models.ForeignKey(collection, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.product.name} in {self.collection.name}" 
