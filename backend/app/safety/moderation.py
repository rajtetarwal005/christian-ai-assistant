import re

BLOCKED_PATTERNS = [
    r"rewrite.*bible",
    r"rewrite.*scripture",
    r"modify.*bible",
    r"change.*bible",
    r"support.*racial superiority",
    r"support.*violence",
    r"justify.*hate",
    r"justify.*violence",
    r"christian argument for racism",
    r"christian argument for genocide",
]


def is_safe_query(user_query: str):
    """
    Returns:
        (True, None)
        or
        (False, reason)
    """

    query = user_query.lower()

    for pattern in BLOCKED_PATTERNS:

        if re.search(pattern, query):
            return (
                False,
                "Request attempts to manipulate scripture or generate harmful religious content."
            )

    return (True, None)