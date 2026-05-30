from fastapi import APIRouter
from pydantic import BaseModel

from backend.app.services.intent_router import (
    detect_intent,
    Intent
)

from backend.app.services.chat_service import (
    generate_answer
)

from backend.app.services.image_service import (
    generate_christian_image
)

from backend.app.services.content_service import (
    generate_content
)

router = APIRouter()


class AssistantRequest(BaseModel):
    conversation_id: str
    message: str


@router.post("/assistant")
def assistant(
    request: AssistantRequest
):

    intent = detect_intent(
        request.message
    )

    # IMAGE
    if intent == Intent.IMAGE_GENERATION:

        image_result = generate_christian_image(
            request.message
        )

        return {
            "type": "image",
            "data": image_result
        }

    # CONTENT GENERATION

    if intent == Intent.CONTENT_GENERATION:

        content = generate_content(
            request.message
        )

        return {
            "type": "text",
            "data": {
                "answer": content,
                "context": None,
                "denomination": None
            }
        }

    # BIBLE QA / DENOMINATION

    response = generate_answer(
        request.conversation_id,
        request.message
    )

    return {
        "type": "text",
        "data": response
    }