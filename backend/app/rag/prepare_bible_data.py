import json
from pathlib import Path

# Bible JSON files folder
BIBLE_DIR = Path("data/bible/Bible-kjv")

# Output file
OUTPUT_FILE = Path("data/processed/all_verses.json")

all_verses = []

# Loop through every JSON file
for bible_file in BIBLE_DIR.glob("*.json"):

    # Skip Books.json
    if bible_file.name == "Books.json":
        continue

    print(f"Processing {bible_file.name}")

    with open(bible_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    book_name = data["book"]

    for chapter in data["chapters"]:

        chapter_number = int(chapter["chapter"])

        for verse in chapter["verses"]:

            verse_number = int(verse["verse"])

            verse_record = {
                "reference": f"{book_name} {chapter_number}:{verse_number}",
                "book": book_name,
                "chapter": chapter_number,
                "verse": verse_number,
                "text": verse["text"]
            }

            all_verses.append(verse_record)

# Create processed folder if not exists
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

# Save output
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(all_verses, f, indent=2, ensure_ascii=False)

print(f"\nTotal verses: {len(all_verses)}")
print(f"Saved to: {OUTPUT_FILE}")