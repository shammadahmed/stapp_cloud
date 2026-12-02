import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq

app = FastAPI(title="Python Teacher API")


# Allow the Vercel frontend to communicate with this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL = os.environ.get("MODEL", "openai/gpt-oss-120b")
SYSTEM = "You are a friendly Python teacher. Answer in 2 short sentences."


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Python Teacher API is running. Open /docs to try it."}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(body: Question):
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="GROQ_API_KEY is not set")
    client = Groq(api_key=api_key)
    reply = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": body.question},
        ],
    )
    return {"answer": reply.choices[0].message.content}
