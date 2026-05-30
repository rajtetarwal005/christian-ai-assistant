import os

from groq import Groq
from dotenv import load_dotenv

load_dotenv("backend/.env")

groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def build_content_prompt(
    request: str,
    denomination: str | None = None
):

    return f"""
You are a Christianity-focused AI assistant.

Create high-quality Christian content.

Requirements:
- Be Biblically respectful.
- Be encouraging and pastoral.
- Do not invent scripture references.
- If scripture is used, cite real references.
- Maintain a warm Christian tone.

User Denomination:
{denomination or "Unknown"}

Request:
{request}
"""


def generate_content(
    request: str,
    denomination: str | None = None
):

    prompt = build_content_prompt(
        request,
        denomination
    )

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content