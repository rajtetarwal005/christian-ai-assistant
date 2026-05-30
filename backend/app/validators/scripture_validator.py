import json
from pathlib import Path


BIBLE_DATA_PATH = Path(
    "data/processed/all_verses.json"
)

# Load all valid references once
with open(
    BIBLE_DATA_PATH,
    "r",
    encoding="utf-8"
) as f:

    verses = json.load(f)

VALID_REFERENCES = {
    verse["reference"]
    for verse in verses
}


def validate_reference(
    reference: str
):
    """
    Returns True if reference exists
    in Bible dataset.
    """

    return reference in VALID_REFERENCES