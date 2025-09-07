import uuid
from django.conf import settings
from django.contrib.auth.hashers import make_password, check_password
from django.db import models
from django.utils.translation import gettext_lazy as _

class Order(models.Model):
    """
    The core model for the entire application.
    It tracks the state of a transaction from creation to completion.
    """
    class Status(models.TextChoices):
        # Initial states
        PENDING = "PENDING", _("Pending Counterparty Confirmation")
        AWAITING_PAYMENT = "AWAITING_PAYMENT", _("Awaiting Payment")
        
        # Active states
        PAYMENT_HELD = "PAYMENT_HELD", _("Payment Held in Escrow")
        PROOF_UPLOADED = "PROOF_UPLOADED", _("Proof Uploaded by Seller")
        AWAITING_SHIPMENT = "AWAITING_SHIPMENT", _("Awaiting Shipment")
        IN_TRANSIT = "IN_TRANSIT", _("In Transit")
        DELIVERED = "DELIVERED", _("Delivered")

        # Completion states
        COMPLETED = "COMPLETED", _("Order Completed")
        CANCELLED = "CANCELLED", _("Order Cancelled")
        REJECTED = "REJECTED", _("Proof Rejected by Buyer")
        DISPUTED = "DISPUTED", _("Disputed")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Parties involved
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='purchase_orders')
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='sale_orders')
    
    # Transaction details
    product = models.ForeignKey('products.Product', on_delete=models.SET_NULL, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_address = models.TextField()
    
    # Status and Security
    status = models.CharField(max_length=50, choices=Status.choices, default=Status.PENDING)
    order_password = models.CharField(_('order password'), max_length=128)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def set_password(self, raw_password):
        """Hashes the raw password and saves it."""
        self.order_password = make_password(raw_password)

    def check_password(self, raw_password):
        """Checks if the provided raw password matches the hashed one."""
        return check_password(raw_password, self.order_password)

    def __str__(self):
        return f"Order {self.id} - {self.status}"

    class Meta:
        ordering = ['-created_at']
