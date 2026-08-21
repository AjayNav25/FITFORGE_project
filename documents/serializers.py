from rest_framework import serializers
from .models import Documents,DocumentLibrary,DocumentInformation
import zipfile

class DocumentZipUploadSerializer(serializers.Serializer):
    zip_file = serializers.FileField()

    def validate_zip_file(self, value):
        if not zipfile.is_zipfile(value):
            raise serializers.ValidationError(
                "The uploaded file is not a valid zip file."
            )
        return value

    def is_valid(self):
        valid = super().is_valid()

        if not valid:
            self._errors = {
                "detail": list(self.errors.values())[0][0]
            }

        return valid
    

class DocumentsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Documents
        fields = "__all__"

class DocumentLibrarySerializer(serializers.ModelSerializer):

    class Meta:
        model = DocumentLibrary
        fields = "__all__"


class DocumentInformationSerializer(serializers.ModelSerializer):

    class Meta:
        model = DocumentInformation
        fields = "__all__"
