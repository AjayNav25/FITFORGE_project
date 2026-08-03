from django.db import models

# Create your models here.

class Customer(models.Model):
    name = models.CharField( max_length=50)
    emial = models.EmailField(max_length=254,unique=True)
    phone = models.IntegerField()
    address = models.CharField(max_length=300)
    password = models.CharField(max_length=50, default="")


    def __str__(self):
        return self.name