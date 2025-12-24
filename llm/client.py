import os
import httpx

# Use the v1beta endpoint and the latest flash model; v1 returns 404 for this model.
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=$GEMINI_API_KEY"

async def call_gemini(prompt: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise Exception("GEMINI_API_KEY not set")

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            f"{GEMINI_URL}?key={api_key}",
            json={
                "contents": [
                    {
                        "parts": [{"text": prompt}]
                    }
                ]
            }
        )

    if response.status_code == 401:
        raise Exception("401 Unauthorized – Invalid API key")
    if response.status_code == 429:
        raise Exception("429 Rate limit exceeded")
    if response.status_code != 200:
        # Bubble up details to debug 404s or other API errors.
        try:
            detail = response.json()
        except Exception:
            detail = response.text
        raise Exception(f"LLM Error: {response.status_code} – {detail}")

    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]
