from django.conf import settings
from django.db import models


class Item(models.Model):

    class ItemType(models.TextChoices):
        LOST = "LOST", "Lost"
        FOUND = "FOUND", "Found"

    class Category(models.TextChoices):
        ELECTRONICS = "ELECTRONICS", "Electronics"
        DOCUMENTS = "DOCUMENTS", "Documents"
        PERSONAL = "PERSONAL", "Personal belongings"
        CLOTHING = "CLOTHING", "Clothing"
        ACCESSORIES = "ACCESSORIES", "Accessories"
        OTHER = "OTHER", "Other"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="items",
    )

    item_type = models.CharField(
        max_length=5,
        choices=ItemType.choices
    )

    title = models.CharField(max_length=120)

    category = models.CharField(
        max_length=12,
        choices=Category.choices
    )

    description = models.TextField()
    location = models.CharField(max_length=180)
    event_date = models.DateField(
        help_text="Date the item was lost or found"
    )

    image = models.ImageField(
        upload_to="items/",
        blank=True,
        null=True
    )

    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.get_item_type_display()}: {self.title}"


class Claim(models.Model):

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"

    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name="claims",
    )

    claimant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="claims_made",
    )

    message = models.TextField()

    status = models.CharField(
        max_length=8,
        choices=Status.choices,
        default=Status.PENDING,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["item", "claimant"],
                name="one_claim_per_user_per_item",
            )
        ]

    def __str__(self):
        return f"Claim by {self.claimant} for {self.item}"