from rest_framework import serializers
from .models import collection

class collectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = collection
        fields = '__all__'