from django.db import models

# Create your models here.
class collection(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=2000)
    

    def __str__(self):
        return self.name