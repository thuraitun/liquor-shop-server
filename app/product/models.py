from django.db import models
import uuid


class Product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image_url = models.URLField(null=True, blank=True)
    price = models.IntegerField()
    is_active = models.BooleanField(default=True)
    # category_id = models.ForeignKey(
    #     "category.Category", on_delete=models.CASCADE, related_name="products"
    # )
    category = models.ForeignKey(
        "category.Category", on_delete=models.CASCADE, related_name="products"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "product"

    def __str__(self):
        return str(self.id)
