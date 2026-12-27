# Tomato Support Chatbot

A customer support chatbot for a food ordering app, built with **FastAPI** and **Google Gemini**. It remembers the conversation separately for each session.

## Features

- Answers questions about orders, refunds, tracking and company policy
- Keeps chat history per session using the `x-session-id` header
- Sends only the last 20 messages to the model
- Runs on the Gemini API free tier

## Tech Stack

Python · FastAPI · Uvicorn · Google Gen AI SDK · python-dotenv

## Getting Started

### 1. Clone

```powershell
git clone https://github.com/AadarshAK2004/tomato-support-chatbot.git
cd tomato-support-chatbot
```

### 2. Install

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Configure

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key
# Optional, default is gemini-3.5-flash-lite
GEMINI_MODEL=gemini-3.5-flash-lite
```
Get a key from [Google AI Studio](https://aistudio.google.com). Never commit `.env`.

## API

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/chat` | Send a plain text message, get a reply |
| DELETE | `/api` | Clear the history of a session |

Both accept an optional `x-session-id` header (default: `default`).

## Project Structure

```
tomato-chatbot/
├── app/
│   ├── __init__.py
│   └── main.py
├── requirements.txt
└── README.md
```

## Limitations

- History is stored in memory and is lost when the server restarts
- No authentication or rate limiting
- No access to real order data