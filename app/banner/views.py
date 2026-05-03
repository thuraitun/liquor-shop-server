from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Banner
from .serializers import BannerSerializer
from .services import BannerService
from ..utils.pagination import CustomPagination


class BannerViewSet(viewsets.ModelViewSet):
    queryset = Banner.objects.all().order_by("-created_at")
    serializer_class = BannerSerializer
    pagination_class = CustomPagination

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ["is_active"]
    ordering_fields = ["created_at"]

    def create(self, request, *args, **kwargs):
        image = request.FILES.get("image")

        is_active = request.data.get("is_active", True)
        if isinstance(is_active, str):
            is_active = is_active.lower() == "true"

        try:
            banner = BannerService.create(image=image, is_active=is_active)
            return Response(BannerSerializer(banner).data, status=201)
        except Exception as e:
            return Response({"error": str(e)}, status=400)

    def update(self, request, pk=None, *args, **kwargs):
        image = request.FILES.get("image")

        is_active = request.data.get("is_active", True)
        if isinstance(is_active, str):
            is_active = is_active.lower() == "true"

        try:
            banner = BannerService.update(
                banner_id=pk,
                image=image,
                is_active=is_active,
            )
            return Response(BannerSerializer(banner).data)
        except Exception as e:
            return Response({"error": str(e)}, status=400)

    def destroy(self, request, pk=None, *args, **kwargs):
        success = BannerService.delete(pk)

        if not success:
            return Response({"error": "Not found"}, status=404)

        return Response(status=204)

    @action(detail=True, methods=["patch"])
    def toggle_active(self, request, pk=None):
        try:
            banner = BannerService.toggle_active(pk)
            return Response(BannerSerializer(banner).data)
        except Exception as e:
            return Response({"error": str(e)}, status=400)
