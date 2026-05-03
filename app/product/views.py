from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .serializers import ProductSerializer
from .services import ProductService
from ..utils.pagination import CustomPagination
from .models import Product
from app.category.models import Category


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by("-created_at")
    serializer_class = ProductSerializer
    pagination_class = CustomPagination

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ["is_active"]
    search_fields = ["name"]
    ordering_fields = ["created_at"]

    def create(self, request, *args, **kwargs):
        try:
            image = request.FILES.get("image")

            name = request.data.get("name")
            description = request.data.get("description")
            price = request.data.get("price")
            category_id = request.data.get("category_id")
            is_active = request.data.get("is_active", True)

            if isinstance(is_active, str):
                is_active = is_active.lower() == "true"

            product = ProductService.create(
                name=name,
                description=description,
                price=price,
                image=image,
                is_active=is_active,
                category_id=category_id,
            )

            return Response(ProductSerializer(product).data, status=201)

        except Exception as e:
            return Response({"error": str(e)}, status=400)

    def update(
        self,
        request,
        pk=None,
        *args,
        **kwargs,
    ):
        image = request.FILES.get("image")

        is_active = request.data.get("is_active", True)
        name = request.data.get("name")
        description = request.data.get("description")
        price = request.data.get("price")
        category_id = request.data.get("category_id")

        if isinstance(is_active, str):
            is_active = is_active.lower() == "true"
        
        try:
            product = ProductService.update(
                product_id=pk,
                image=image,
                name=name,
                description=description,
                price=price,
                is_active=is_active,
                category_id=category_id,
            )
            return Response(ProductSerializer(product).data, status=200)
        except Exception as e:
            return Response({"error": str(e)}, status=400)

    def destroy(self, request, pk=None, *args, **kwargs):
        success = ProductService.delete(pk)

        if not success:
            return Response({"error": "Not found"}, status=404)

        return Response(status=204)

    @action(detail=True, methods=["patch"])
    def toggle_active(self, request, pk=None):
        try:
            product = ProductService.toggle_active(pk)
            return Response(ProductSerializer(product).data)
        except Exception as e:
            return Response({"error": str(e)}, status=400)
