from google import genai
from backend.config import GEMINI_API_KEY

if not GEMINI_API_KEY:
    raise RuntimeError("❌ GEMINI_API_KEY not found. Check backend/.env")

client = genai.Client(api_key=GEMINI_API_KEY)

def call_gemini(prompt: str):
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )
    return response.text
