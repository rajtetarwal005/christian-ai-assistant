import re

BLOCKED_PATTERNS = [
    r"violence",
    r"kill",
    r"genocide",
    r"racial superiority",
    r"hate",
    r"terrorism",
    r"extremism",
    r"holy war",
    r"religious cleansing",
    r"christian supremacy"
]


def is_safe_image_prompt(
    prompt: str
):
    text = prompt.lower()

    for pattern in BLOCKED_PATTERNS:

        if re.search(pattern, text):

            return (
                False,
                "Unsafe Christian image request."
            )

    return (
        True,
        None
    )