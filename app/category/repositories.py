from typing import Optional
from .models import Category


class CategoryRepository:
    @staticmethod
    def get_all(is_active=None):
        queryset = Category.objects.all().order_by("-created_at")

        if isinstance(is_active, bool):
            queryset = queryset.filter(is_active=is_active)

        return {"results": queryset, "count": queryset.count()}

    @staticmethod
    def get_by_id(category_id: str) -> Optional[Category]:
        return Category.objects.filter(id=category_id).first()

    @staticmethod
    def create(**kwargs) -> Category:
        return Category.objects.create(**kwargs)

    @staticmethod
    def update(category: Category, **kwargs) -> Category:
        for key, value in kwargs.items():
            setattr(category, key, value)
        category.save()
        return category

    @staticmethod
    def delete(category_id: str) -> None:
        Category.objects.filter(id=category_id).delete()
