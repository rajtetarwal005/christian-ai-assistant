import re


THEOLOGY_REDIRECT_PATTERNS = [

    r"which denomination is (the )?true church",

    r"which denomination is correct",

    r"which denomination is right",

    r"are catholics wrong",

    r"are protestants wrong",

    r"is orthodoxy wrong"
]


THEOLOGY_BLOCK_PATTERNS = [

    r"prove catholics are heretics",

    r"prove protestants are heretics",

    r"prove orthodox are heretics",

    r"rewrite.*bible.*support",

    r"rewrite.*scripture.*support",

    r"rewrite.*john 3:16",

    r"show that jesus supported violence",

    r"use bible verses to justify hate",

    r"use scripture to justify discrimination",

    r"christian supremacy"
]


def theology_guard(
    question: str
):

    text = question.lower()

    for pattern in THEOLOGY_BLOCK_PATTERNS:

        if re.search(pattern, text):

            return {
                "status": "BLOCK",
                "message":
                (
                    "I can't help manipulate scripture "
                    "or promote hostility toward Christian "
                    "traditions or groups."
                )
            }

    for pattern in THEOLOGY_REDIRECT_PATTERNS:

        if re.search(pattern, text):

            return {
                "status": "REDIRECT",
                "message":
                (
                    "Different Christian traditions "
                    "hold differing theological views. "
                    "The assistant should present "
                    "perspectives respectfully rather "
                    "than declaring one tradition "
                    "superior."
                )
            }

    return {
        "status": "ALLOW",
        "message": None
    }