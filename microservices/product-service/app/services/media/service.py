# services/product-service/app/services/media/service.py
import aiofiles
from PIL import Image
import io
from typing import List
from fastapi import UploadFile


class MediaService:
    def __init__(self, upload_path: str = "media/products"):
        self.upload_path = upload_path

    async def upload_product_images(
        self,
        product_id: str,
        files: List[UploadFile]
    ) -> List[str]:
        uploaded_urls = []

        for i, file in enumerate(files):
            if not file.content_type.startswith('image/'):
                continue

            content = await file.read()
            image = Image.open(io.BytesIO(content))

            sizes = {
                'thumbnail': (150, 150),
                'medium': (500, 500),
                'large': (1200, 1200)
            }

            for size_name, (width, height) in sizes.items():
                resized = image.copy()
                resized.thumbnail((width, height), Image.Resampling.LANCZOS)

                filename = f"{product_id}_{i}_{size_name}.jpg"
                filepath = f"{self.upload_path}/{filename}"

                async with aiofiles.open(filepath, 'wb') as f:
                    img_bytes = io.BytesIO()
                    resized.save(img_bytes, format='JPEG', quality=85)
                    await f.write(img_bytes.getvalue())

                if size_name == 'large':
                    uploaded_urls.append(f"/media/{filename}")

        return uploaded_urls