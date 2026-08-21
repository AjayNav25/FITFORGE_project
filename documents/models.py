from django.db import models

# Create your models here.
STATUS_CHOICES = (
    ("Active", "Active"),
    ("Inactive", "Inactive"),
)


class Documents(models.Model):
    title = models.CharField( max_length=250)
    file = models.FileField( upload_to="documents/", max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    





class DocumentLibrary(models.Model):

    document_id = models.BigAutoField(
        primary_key=True,
        help_text="Document Identity in library"
    )

    document_name = models.CharField(
        max_length=255,
        help_text="Document Name"
    )

    document_type = models.CharField(
        max_length=20,
        help_text="Document Type"
    )

    document_size = models.BigIntegerField(
        default=0,
        help_text="Document size in bytes"
    )

    document_url = models.TextField(
        blank=True,
        null=True,
        help_text="Document URL"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Active",
        help_text="Document status"
    )

    is_deleted = models.BooleanField(
        default=False,
        help_text="Document deleted status"
    )

    created_by = models.IntegerField(
        default=0,
        help_text="User who created the document"
    )

    module_name = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Module name"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_by = models.IntegerField(
        default=0,
        help_text="User who updated the document"
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.document_name
    


class DocumentInformation(models.Model):

    documentinformation_id = models.BigAutoField(
        primary_key=True,
        help_text="Document information identity"
    )

    document = models.ForeignKey(
        DocumentLibrary,
        on_delete=models.CASCADE,
        related_name="information",
        help_text="Document library identity"
    )

    title = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Document title"
    )

    description = models.TextField(
        blank=True,
        null=True,
        help_text="Document description"
    )

    document_license = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Document license"
    )

    acquire_license_page = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="License page"
    )

    document_slug = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Document slug"
    )

    module_name = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Module name"
    )

    document_url = models.TextField(
        blank=True,
        null=True,
        help_text="Document URL"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Active"
    )

    is_deleted = models.BooleanField(
        default=False
    )

    document_timestamp = models.CharField(
        max_length=54,
        blank=True,
        null=True,
        help_text="Date used in UI YYMMDDHHMMSS"
    )