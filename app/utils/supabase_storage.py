import uuid
from app.utils.supabase_client import supabase


class SupabaseStorage:
    def __init__(self, bucket: str):
        self.bucket = bucket

    # ------------------------
    # Helpers
    # ------------------------
    def extract_path_from_url(self, url: str) -> str | None:
        if not url:
            return None

        try:
            return url.split(f"/{self.bucket}/")[1]
        except IndexError:
            return None

    # ------------------------
    # Upload
    # ------------------------
    def upload(self, file, folder: str = "") -> str:
        """
        Upload file to Supabase with unique name
        """
        ext = file.name.split(".")[-1]
        file_name = f"{uuid.uuid4()}.{ext}"
        file_path = f"{folder}/{file_name}" if folder else file_name

        print("UPLOAD PATH:", file_path)

        supabase.storage.from_(self.bucket).upload(
            file_path,
            file.read(),
            {"content-type": file.content_type},
        )

        return supabase.storage.from_(self.bucket).get_public_url(file_path)

    # ------------------------
    # Delete
    # ------------------------
    def delete(self, path_or_url: str):
        """
        Delete file using path or full URL
        """
        if not path_or_url:
            return

        # detect if it's full URL or already path
        if path_or_url.startswith("http"):
            path = self.extract_path_from_url(path_or_url)
        else:
            path = path_or_url

        print("DELETE PATH:", path)

        if path:
            res = supabase.storage.from_(self.bucket).remove([path])
            print("SUPABASE DELETE RESPONSE:", res)

    # ------------------------
    # Replace (delete + upload)
    # ------------------------
    def replace(self, old_url: str, new_file, folder: str = "") -> str:
        """
        Replace existing file safely
        """
        if old_url:
            self.delete(old_url)

        return self.upload(new_file, folder)