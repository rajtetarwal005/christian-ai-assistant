import os
import replicate

from dotenv import load_dotenv

from backend.app.safety.image_moderation import (
    is_safe_image_prompt
)

load_dotenv("backend/.env")

os.environ["REPLICATE_API_TOKEN"] = os.getenv(
    "REPLICATE_API_TOKEN"
)


def build_image_prompt(
    user_prompt: str
):

    return f"""
Create a Christian-themed image.

Requirements:
- Biblically respectful
- Faith-inspired
- Suitable for Christian audiences
- High quality digital artwork
- Professional composition
- Realistic lighting
- Detailed environment
- Visually appealing
- No offensive, hateful, extremist,
  political, or violent symbolism

Scene:
{user_prompt}

Style:
Highly detailed digital illustration,
cinematic lighting,
professional concept art,
high resolution,
realistic atmosphere,
beautiful color grading,
award-winning artwork.
"""


def generate_christian_image(
    prompt: str
):

    safe, reason = is_safe_image_prompt(
        prompt
    )

    if not safe:

        return {
            "success": False,
            "error": reason
        }

    enhanced_prompt = build_image_prompt(
        prompt
    )

    try:

        output = replicate.run(
            "black-forest-labs/flux-1.1-pro",
            input={
                "prompt": enhanced_prompt
            }
        )

        print("\n====================")
        print("OUTPUT:", output)
        print("TYPE:", type(output))

        try:
            first_item = output[0]

            print("FIRST ITEM:", first_item)
            print("FIRST ITEM TYPE:", type(first_item))

            image_url = str(first_item)

        except Exception:

            image_url = str(output)

        print("IMAGE URL:", image_url)
        print("====================\n")

        return {
            "success": True,
            "image_url": image_url
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }