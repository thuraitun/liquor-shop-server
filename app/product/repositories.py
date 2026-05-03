from typing import Optional
from .models import Product


class ProductRepository:
    @staticmethod
    def get_all(is_active=None):
        queryset = Product.objects.all().order_by("-created_at")

        if isinstance(is_active, bool):
            queryset = queryset.filter(is_active=is_active)

        return {"results": queryset, "count": queryset.count()}

    @staticmethod
    def get_by_id(product_id: str) -> Optional[Product]:
        return Product.objects.filter(id=product_id).first()

    @staticmethod
    def create(**kwargs) -> Product:
        return Product.objects.create(**kwargs)

    @staticmethod
    def update(product: Product, **kwargs) -> Product:
        for key, value in kwargs.items():
            setattr(product, key, value)
        product.save()
        return product

    @staticmethod
    def delete(product_id: str) -> None:
        Product.objects.filter(id=product_id).delete()
