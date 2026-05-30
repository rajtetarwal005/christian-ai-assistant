from enum import Enum


class Intent(str, Enum):
    DENOMINATION_UPDATE = "DENOMINATION_UPDATE"
    BIBLE_QA = "BIBLE_QA"
    CONTENT_GENERATION = "CONTENT_GENERATION"
    IMAGE_GENERATION = "IMAGE_GENERATION"
    UNKNOWN = "UNKNOWN"


def detect_intent(
    message: str
):
    text = message.lower()

    # denomination update
    if any(
        phrase in text
        for phrase in [
            "i am catholic",
            "i am protestant",
            "i am orthodox",
            "i am baptist",
            "i am lutheran",
            "i am anglican",
            "i am methodist"
        ]
    ):
        return Intent.DENOMINATION_UPDATE

    # image generation
    if any(
        word in text
        for word in [
            "generate image",
            "create image",
            "draw",
            "illustrate",
            "christian image"
        ]
    ):
        return Intent.IMAGE_GENERATION

    # christian content generation
    if any(
        phrase in text
        for phrase in [
            "write a sermon",
            "write a prayer",
            "write a devotional",
            "write a christian post",
            "write christian content"
        ]
    ):
        return Intent.CONTENT_GENERATION

    return Intent.BIBLE_QA