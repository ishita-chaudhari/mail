from app.core.supabase import supabase
from fastapi import UploadFile
import uuid

BUCKET_NAME = "solar-bill"

async def upload_bill_image(
    user_id: int,
    file: UploadFile
):

    ext = file.filename.split(".")[-1]

    unique_name = f"{uuid.uuid4()}.{ext}"

    file_path = f"users/{user_id}/{unique_name}"

    content = await file.read()

    supabase.storage.from_(BUCKET_NAME).upload(
        path=file_path,
        file=content,
        file_options={
            "content-type": file.content_type
        }
    )

    return file_path


def get_signed_url(path: str):

    response = supabase.storage \
        .from_(BUCKET_NAME) \
        .create_signed_url(
            path,
            3600
        )

    return response["signedURL"]