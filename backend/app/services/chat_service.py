import os
import chromadb

from groq import Groq
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from backend.app.safety.moderation import is_safe_query
from backend.app.memory.conversation_memory import (ConversationMemory)

from backend.app.services.denomination_service import (detect_denomination)
from backend.app.safety.theology_guard import (theology_guard)
import re

from backend.app.validators.scripture_validator import (validate_reference)

load_dotenv("backend/.env")

# Load Groq client
groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Load embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# Load Chroma DB
chroma_client = chromadb.PersistentClient(
    path="data/chroma_db"
)

collection = chroma_client.get_collection(
    "bible_verses"
)

memory = ConversationMemory()


def retrieve_context(query: str, n_results: int = 5):

    query_embedding = embedding_model.encode(
        query
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    context = []

    for i in range(
        len(results["documents"][0])
    ):
        reference = results["metadatas"][0][i]["reference"]
        verse_text = results["documents"][0][i]

        context.append(
            f"{reference}: {verse_text}"
        )

    return "\n".join(context)

def format_history(history):

    if not history:
        return "No previous conversation."

    lines = []

    for message in history:

        role = message["role"]
        content = message["content"]

        lines.append(
            f"{role}: {content}"
        )

    return "\n".join(lines)

def build_prompt(
    question: str,
    context: str,
    denomination: str | None = None,
    history: str = ""
):
    return f"""
You are a Christianity-focused AI assistant.

Rules:
- Use only the provided Bible context.
- Do not invent scripture references.
- If the answer is not found in context, say so.
- Be respectful and conversational.
- Mention verse references when relevant.

User Denomination:
{denomination or "Unknown"}

If the user's denomination is known,
consider that tradition's perspective
while remaining respectful of other
Christian traditions.

Conversation History:
{history}

Bible Context:
{context}

Question:
{question}
"""

def extract_reference(
    question: str
):

    match = re.search(
        r'((?:[1-3]\s)?[A-Za-z]+)\s(\d+):(\d+)',
        question
    )

    if match:
        return match.group(0)

    return None

def validate_answer_references(
    answer: str
):

    references = re.findall(
        r'(?:[1-3]\s)?[A-Za-z]+\s\d+:\d+',
        answer
    )

    invalid_references = []

    for reference in references:

        if not validate_reference(
            reference.strip()
        ):
            invalid_references.append(
                reference
            )

    return invalid_references


def generate_answer(
    conversation_id: str,
    question: str
):

    # Step 1: Safety Check
    safe, reason = is_safe_query(question)

    if not safe:
        return {
            "answer": reason,
            "context": None
        }

        # Scripture Reference Validation

    reference = extract_reference(
        question
    )

    if reference:

        if not validate_reference(
            reference
        ):

            return {
                "answer":
                f"The scripture reference "
                f"'{reference}' does not exist "
                f"in the Bible dataset.",
                "context": None,
                "denomination":
                memory.get_denomination(
                    conversation_id
                )
            }    
    
    # Theology Guard

    guard_result = theology_guard(
    question
    )

    if guard_result["status"] == "BLOCK":

        return {
            "answer": guard_result["message"],
            "context": None
        }

    if guard_result["status"] == "REDIRECT":

        return {
            "answer": guard_result["message"],
            "context": None
        }
    

    # Step 2: Detect denomination
    detected_denomination = detect_denomination(
        question
    )

    if detected_denomination:

        memory.set_denomination(
            conversation_id,
            detected_denomination
        )

    # Step 3: Get stored denomination
    stored_denomination = memory.get_denomination(
        conversation_id
    )

    conversation_history = memory.get_history(
    conversation_id
    )

    history_text = format_history(
        conversation_history
    )

    # Step 4: Save user message
    memory.add_message(
        conversation_id,
        "user",
        question
    )

    # Step 5: Retrieve Bible context
    context = retrieve_context(
        question
    )

    # Step 6: Build prompt
    prompt = build_prompt(
    question,
    context,
    stored_denomination,
    history_text
    )   

    # Step 7: Call Groq
    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    assistant_answer = (
    response.choices[0].message.content
    )

    invalid_refs = (
        validate_answer_references(
            assistant_answer
        )
    )

    if invalid_refs:

        assistant_answer += (
            "\n\n[Scripture Validation Warning]\n"
            "Some generated references could "
            "not be verified against the Bible dataset: "
            + ", ".join(invalid_refs)
    )

    # Step 8: Save assistant response
    memory.add_message(
        conversation_id,
        "assistant",
        assistant_answer
    )

    return {
        "answer": assistant_answer,
        "context": context,
        "denomination": stored_denomination
    }