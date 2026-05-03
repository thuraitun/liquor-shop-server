from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .serializers import CategorySerializer
from .services import CategoryService
from ..utils.pagination import CustomPagination
from .models import Category


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by("-created_at")
    serializer_class = CategorySerializer
    pagination_class = CustomPagination

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ["is_active"]
    search_fields = ["name"]
    ordering_fields = ["created_at"]

    def create(self, request, *args, **kwargs):
        image = request.FILES.get("image")

        is_active = request.data.get("is_active", True)
        name = request.data.get("name")
        description = request.data.get("description")

        if isinstance(is_active, str):
            is_active = is_active.lower() == "true"

        try:
            category = CategoryService.create(image=image, is_active=is_active, name=name, description=description)
            return Response(CategorySerializer(category).data, status=201)
        except Exception as e:
            return Response({"error": str(e)}, status=400)

    def update(self, request, pk=None, *args, **kwargs):
        image = request.FILES.get("image")

        is_active = request.data.get("is_active", True)
        name = request.data.get("name")
        description = request.data.get("description")

        if isinstance(is_active, str):
            is_active = is_active.lower() == "true"

        try:
            category = CategoryService.update(
                category_id=pk,
                image=image,
                name=name,
                description=description,
                is_active=is_active,
            )
            return Response(CategorySerializer(category).data)
        except Exception as e:
            return Response({"error": str(e)}, status=400)

    def destroy(self, request, pk=None, *args, **kwargs):
        success = CategoryService.delete(pk)

        if not success:
            return Response({"error": "Not found"}, status=404)

        return Response(status=204)

    @action(detail=True, methods=["patch"])
    def toggle_active(self, request, pk=None):
        try:
            category = CategoryService.toggle_active(pk)
            return Response(CategorySerializer(category).data)
        except Exception as e:
            return Response({"error": str(e)}, status=400)
