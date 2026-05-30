import json
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Chroma database
client = chromadb.PersistentClient(path="data/chroma_db")

collection = client.get_or_create_collection(
    name="bible_verses"
)

# Load processed verses
with open(
    "data/processed/all_verses.json",
    "r",
    encoding="utf-8"
) as f:
    verses = json.load(f)

print(f"Loaded {len(verses)} verses")

batch_size = 500

for i in range(0, len(verses), batch_size):

    batch = verses[i:i + batch_size]

    documents = []
    ids = []
    metadatas = []

    for verse in batch:

        documents.append(verse["text"])

        ids.append(
            verse["reference"]
        )

        metadatas.append(
            {
                "reference": verse["reference"],
                "book": verse["book"],
                "chapter": verse["chapter"],
                "verse": verse["verse"]
            }
        )

    embeddings = model.encode(
        documents,
        show_progress_bar=False
    ).tolist()

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(
        f"Processed {min(i + batch_size, len(verses))}"
        f"/{len(verses)} verses"
    )

print("\nBible embeddings created successfully.")