from django.db import models
from customer.models import Customer
from api.models import Product
# Create your models here.

class Cart(models.Model):

    user = models.ForeignKey(Customer, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.id)


class cartItem(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE,related_name="Item")
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name="cartItem")
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return f"{self.product.name} - {self.quantity}"



class Order(models.Model):  
    user = models.ForeignKey(
        Customer, 
        on_delete=models.SET_NULL, 
        null=True,
        blank=True
        )
    cart = models.ForeignKey(
        Cart,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
        )
    created_at = models.DateTimeField(auto_now_add=True) 
    orderdate = models.DateTimeField()
    status = models.CharField(max_length=50,default='pending')


class Orderitem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete = models.SET_NULL,
        null = True,
        blank = True,
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.SET_NULL,
        null = True,
        blank = True,
        )
    quantity = models.PositiveIntegerField(default=1)
    prince =  models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)











    
