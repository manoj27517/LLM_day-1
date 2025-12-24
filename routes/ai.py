from fastapi import APIRouter, HTTPException
from llm.client import call_gemini
from llm.prompts import summarize_prompt, explain_code_prompt

router = APIRouter()

@router.post("/summarize")
async def summarize_text(payload: dict):
    text = payload.get("text")
    if not text:
        raise HTTPException(status_code=400, detail="Text is required")

    prompt = summarize_prompt(text)
    summary = await call_gemini(prompt)
    return {"summary": summary}


@router.post("/explain")
async def explain_code(payload: dict):
    code = payload.get("code")
    spec = payload.get("spec")

    if not code or not spec:
        raise HTTPException(status_code=400, detail="Code and spec are required")

    prompt = explain_code_prompt(code, spec)
    explanation = await call_gemini(prompt)
    return {"explanation": explanation}
