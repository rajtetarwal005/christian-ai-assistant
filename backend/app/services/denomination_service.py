import re


DENOMINATIONS = [
    "catholic",
    "protestant",
    "orthodox",
    "baptist",
    "methodist",
    "presbyterian",
    "pentecostal",
    "anglican",
    "lutheran",
    "non-denominational"
]


def detect_denomination(
    message: str
):
    """
    Detect denomination from user message.
    """

    message = message.lower()

    for denomination in DENOMINATIONS:

        pattern = rf"\b{re.escape(denomination)}\b"

        if re.search(pattern, message):
            return denomination.title()

    return None