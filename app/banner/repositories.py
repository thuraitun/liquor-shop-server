from typing import Optional
from .models import Banner


class BannerRepository:
    @staticmethod
    def get_all(is_active=None):
        queryset = Banner.objects.all().order_by("-created_at")

        if isinstance(is_active, bool):
            queryset = queryset.filter(is_active=is_active)

        return {"results": queryset, "count": queryset.count()}

    @staticmethod
    def get_by_id(banner_id: str) -> Optional[Banner]:
        return Banner.objects.filter(id=banner_id).first()

    @staticmethod
    def create(**kwargs) -> Banner:
        return Banner.objects.create(**kwargs)

    @staticmethod
    def update(banner: Banner, **kwargs) -> Banner:
        for key, value in kwargs.items():
            setattr(banner, key, value)
        banner.save()
        return banner

    @staticmethod
    def delete(banner_id: str) -> None:
        Banner.objects.filter(id=banner_id).delete()
