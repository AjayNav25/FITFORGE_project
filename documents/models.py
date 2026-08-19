from django.db import models

# Create your models here.

class Documents(models.Model):
    title = models.CharField( max_length=250)
    file = models.FileField( upload_to="documents/", max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title