from django.db import models
import uuid

class Product(models.Model):
    """
    Represents a product or service being transacted.
    This is linked to an Order to provide details about the transaction item.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """
        Returns the title of the product, which is used in the Django admin
        and other string representations of the object.
        """
        return self.title

