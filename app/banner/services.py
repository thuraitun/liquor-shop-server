import uuid
from .repositories import BannerRepository
from app.utils.supabase_client import supabase


class BannerService:
    BUCKET = "shop_images"

    # ------------------------
    # Helpers
    # ------------------------
    @staticmethod
    def extract_path_from_url(url: str) -> str:
        if not url:
            return None

        try:
            return url.split(f"/{BannerService.BUCKET}/")[1]
        except IndexError:
            return None

    @staticmethod
    def delete_image(url: str):
        path = BannerService.extract_path_from_url(url)

        print("DELETE URL:", url)
        print("EXTRACTED PATH:", path)

        if path:
            res = supabase.storage.from_(BannerService.BUCKET).remove([path])
            print("SUPABASE DELETE RESPONSE:", res)

    @staticmethod
    def upload_image(file, folder="banner") -> str:
        """
        Upload image with unique filename (prevents overwrite)
        """
        ext = file.name.split(".")[-1]
        file_name = f"{uuid.uuid4()}.{ext}"
        file_path = f"{folder}/{file_name}"

        print("UPLOADING PATH:", file_path)

        supabase.storage.from_(BannerService.BUCKET).upload(
            file_path,
            file.read(),
            {"content-type": file.content_type},
        )

        return supabase.storage.from_(BannerService.BUCKET).get_public_url(file_path)

    # ------------------------
    # CRUD
    # ------------------------
    @staticmethod
    def get_all(is_active=None):
        return BannerRepository.get_all(is_active=is_active)

    @staticmethod
    def get_by_id(banner_id: str):
        banner = BannerRepository.get_by_id(banner_id)
        if not banner:
            raise Exception("Banner not found")
        return banner

    @staticmethod
    def create(image=None, is_active=True):
        if not image:
            raise Exception("Image is required")

        image_url = BannerService.upload_image(image)

        return BannerRepository.create(image_url=image_url, is_active=is_active)

    @staticmethod
    def update(banner_id: str, image=None, is_active=None):
        banner = BannerRepository.get_by_id(banner_id)

        if not banner:
            raise Exception("Banner not found")

        update_data = {}

        if image:
            if banner.image_url:
                BannerService.delete_image(banner.image_url)

            new_url = BannerService.upload_image(image)
            update_data["image_url"] = new_url

        if is_active is not None:
            update_data["is_active"] = is_active

        return BannerRepository.update(banner, **update_data)

    @staticmethod
    def delete(banner_id: str):
        banner = BannerRepository.get_by_id(banner_id)

        if not banner:
            return False

        if banner.image_url:
            BannerService.delete_image(banner.image_url)

        BannerRepository.delete(banner_id)
        return True

    @staticmethod
    def toggle_active(banner_id: str):
        banner = BannerRepository.get_by_id(banner_id)

        if not banner:
            raise Exception("Banner not found")

        banner.is_active = not banner.is_active
        banner.save()

        return banner
