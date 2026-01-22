from openai import OpenAI
from backend.config import OPENAI_API_KEY

if not OPENAI_API_KEY:
    raise RuntimeError("❌ OPENAI_API_KEY not found. Check backend/.env")

client = OpenAI(api_key=OPENAI_API_KEY)

def call_openai(prompt: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
