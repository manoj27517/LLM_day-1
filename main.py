from fastapi import FastAPI
from routes.ai import router
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Backend Helper API")

app.include_router(router, prefix="/ai")

@app.get("/")
def root():
    return {"message": "AI Backend Helper API running"}
