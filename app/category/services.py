import uuid
from .repositories import CategoryRepository
from app.utils.supabase_client import supabase


class CategoryService:
    BUCKET = "shop_images"

    # ------------------------
    # Helpers
    # ------------------------
    @staticmethod
    def extract_path_from_url(url: str) -> str:
        if not url:
            return None

        try:
            return url.split(f"/{CategoryService.BUCKET}/")[1]
        except IndexError:
            return None

    @staticmethod
    def delete_image(url: str):
        path = CategoryService.extract_path_from_url(url)

        print("DELETE URL:", url)
        print("EXTRACTED PATH:", path)

        if path:
            res = supabase.storage.from_(CategoryService.BUCKET).remove([path])
            print("SUPABASE DELETE RESPONSE:", res)

    @staticmethod
    def upload_image(file, folder="category") -> str:
        """
        Upload image with unique filename (prevents overwrite)
        """
        ext = file.name.split(".")[-1]
        file_name = f"{uuid.uuid4()}.{ext}"
        file_path = f"{folder}/{file_name}"

        print("UPLOADING PATH:", file_path)

        supabase.storage.from_(CategoryService.BUCKET).upload(
            file_path,
            file.read(),
            {"content-type": file.content_type},
        )

        return supabase.storage.from_(CategoryService.BUCKET).get_public_url(file_path)

    # ------------------------
    # CRUD
    # ------------------------
    @staticmethod
    def get_all(is_active: None):
        return CategoryRepository.get_all(is_active=is_active)

    @staticmethod
    def get_by_id(category_id: str):
        category = CategoryRepository.get_by_id(category_id)
        if not category:
            raise Exception("Category not found")
        return category

    @staticmethod
    def create(name=None, description=None, image=None, is_active=True):
        if not name:
            raise Exception("Name is required")

        if image:
            image_url = CategoryService.upload_image(image)

        if not image:
            raise Exception("Image is required")

        return CategoryRepository.create(
            image_url=image_url, name=name, description=description, is_active=is_active
        )

    @staticmethod
    def update(
        category_id: str, image=None, name=None, description=None, is_active=None
    ):
        category = CategoryRepository.get_by_id(category_id)

        if not category:
            raise Exception("Category not found")

        update_data = {}

        if image:
            if category.image_url:
                CategoryService.delete_image(category.image_url)

            new_url = CategoryService.upload_image(image)
            update_data["image_url"] = new_url

        if is_active is not None:
            update_data["is_active"] = is_active
        
        if name:
            update_data["name"] = name

        if description:
            update_data["description"] = description

        return CategoryRepository.update(category, **update_data)

    @staticmethod
    def delete(category_id: str):
        category = CategoryRepository.get_by_id(category_id)

        if not category:
            return False

        CategoryService.delete_image(category.image_url)

        CategoryRepository.delete(category_id)
        return True

    @staticmethod
    def toggle_active(category_id: str):
        category = CategoryRepository.get_by_id(category_id)

        if not category:
            raise Exception("Category not found")

        category.is_active = not category.is_active
        category.save()

        return category
