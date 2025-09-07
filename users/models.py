import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    """
    Custom User model to extend Django's default user.
    This model is the central point for all user-related data.
    """
    class Role(models.TextChoices):
        BUYER = "BUYER", _("Buyer")
        SELLER = "SELLER", _("Seller")
        COURIER = "COURIER", _("Courier")

    # Override the username field to be optional
    username = models.CharField(max_length=150, unique=True, null=True, blank=True)
    email = models.EmailField(_('email address'), unique=True)
    phone_number = models.CharField(_('phone number'), max_length=20, unique=True, null=True, blank=True)
    role = models.CharField(_('role'), max_length=50, choices=Role.choices, default=Role.BUYER)

    # Use email as the default username for authentication
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    # --- THE FIX IS HERE ---
    # We add unique related_name arguments to avoid clashes with the default User model.
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_user_groups',  # Unique name
        blank=True,
        verbose_name=_('groups'),
        help_text=_('The groups this user belongs to. A user will get all permissions granted to each of their groups.'),
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_user_permissions',  # Unique name
        blank=True,
        verbose_name=_('user permissions'),
        help_text=_('Specific permissions for this user.'),
    )
    # --- END OF FIX ---

    def __str__(self):
        return self.email

