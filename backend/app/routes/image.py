from fastapi import APIRouter
from pydantic import BaseModel

from backend.app.services.image_service import (generate_christian_image)

router = APIRouter()


class ImageRequest(BaseModel):
    prompt: str


@router.post("/generate-image")
def generate_image(
    request: ImageRequest
):

    result = generate_christian_image(
        request.prompt
    )

    return result