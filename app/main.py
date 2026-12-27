import os
from fastapi import Body, FastAPI, Header, HTTPException
from google.genai import errors, types
from dotenv import load_dotenv
from fastapi.responses import PlainTextResponse
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

SYSTEM_PROMPT = (
    "You are a polite support agent for Tomato, a food ordering app. "
    "Help only with orders, refunds, tracking and company policy. "
    "Never invent order details."
)

app = FastAPI(title="Tomato Chat API")
sessions: dict[str, list] = {}


@app.post("/api/chat", response_class=PlainTextResponse)
async def chat(
    message: str = Body(..., media_type="text/plain"),
    x_session_id: str = Header("default"),
) -> str:
    history = sessions.get(x_session_id, [])
    user = {"role": "user", "parts": [{"text": message}]}
    response = await client.aio.models.generate_content(
        model=MODEL,
        contents=[*history, user],
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )
    answer = response.text or "Sorry, I could not generate a reply."
    reply = {"role": "model", "parts": [{"text": answer}]}
    sessions[x_session_id] = (history + [user, reply])[-20:]
    return answer


@app.delete("/api")
async def clear(x_session_id: str = Header("default")) -> None:
    sessions.pop(x_session_id, None)