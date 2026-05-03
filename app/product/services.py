import uuid

from app.category.models import Category
from .repositories import ProductRepository
from app.utils.supabase_client import supabase


class ProductService:
    BUCKET = "shop_images"

    # ------------------------
    # Helpers
    # ------------------------
    @staticmethod
    def extract_path_from_url(url: str) -> str:
        if not url:
            return None

        try:
            return url.split(f"/{ProductService.BUCKET}/")[1]
        except IndexError:
            return None

    @staticmethod
    def delete_image(url: str):
        path = ProductService.extract_path_from_url(url)

        print("DELETE URL:", url)
        print("EXTRACTED PATH:", path)

        if path:
            res = supabase.storage.from_(ProductService.BUCKET).remove([path])
            print("SUPABASE DELETE RESPONSE:", res)

    @staticmethod
    def upload_image(file, folder="product") -> str:
        """
        Upload image with unique filename (prevents overwrite)
        """
        ext = file.name.split(".")[-1]
        file_name = f"{uuid.uuid4()}.{ext}"
        file_path = f"{folder}/{file_name}"

        print("UPLOADING PATH:", file_path)

        supabase.storage.from_(ProductService.BUCKET).upload(
            file_path,
            file.read(),
            {"content-type": file.content_type},
        )

        return supabase.storage.from_(ProductService.BUCKET).get_public_url(file_path)

    # ------------------------
    # CRUD
    # ------------------------
    @staticmethod
    def get_all(is_active: None):
        return ProductRepository.get_all(is_active=is_active)

    @staticmethod
    def get_by_id(product_id: str):
        product = ProductRepository.get_by_id(product_id)
        if not product:
            raise Exception("Product not found")
        return product

    @staticmethod
    def create(
        name=None,
        description=None,
        price=None,
        image=None,
        is_active=True,
        category_id=None,
    ):
        if not name:
            raise Exception("Name is required")

        if image:
            image_url = ProductService.upload_image(image)

        if not image:
            raise Exception("Image is required")

        if not price:
            raise Exception("Price is required")

        if not category_id:
            raise Exception("Category is required")

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            raise Exception("Invalid category")

        return ProductRepository.create(
            image_url=image_url,
            name=name,
            description=description,
            price=price,
            is_active=is_active,
            category=category,
        )

    @staticmethod
    def update(
        product_id: str,
        name=None,
        description=None,
        price=None,
        image=None,
        is_active=True,
        category_id=None,
    ):
        product = ProductRepository.get_by_id(product_id)

        if not product:
            raise Exception("Product not found")

        update_data = {}

        if image:
            if product.image_url:
                ProductService.delete_image(product.image_url)

            new_url = ProductService.upload_image(image)
            update_data["image_url"] = new_url

        if is_active is not None:
            update_data["is_active"] = is_active

        if name:
            update_data["name"] = name

        if description:
            update_data["description"] = description

        if price:
            update_data["price"] = price

        try:
            if category_id:
                category = Category.objects.get(id=category_id)
                update_data["category"] = category
        except Category.DoesNotExist:
            raise Exception("Invalid category")

        return ProductRepository.update(product, **update_data)

    @staticmethod
    def delete(product_id: str):
        product = ProductRepository.get_by_id(product_id)

        if not product:
            return False

        ProductService.delete_image(product.image_url)

        ProductRepository.delete(product_id)
        return True

    @staticmethod
    def toggle_active(product_id: str):
        product = ProductRepository.get_by_id(product_id)

        if not product:
            raise Exception("Product not found")

        product.is_active = not product.is_active
        product.save()

        return product
