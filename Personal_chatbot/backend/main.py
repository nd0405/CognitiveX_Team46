from fastapi import FastAPI, HTTPException   # ✅ add HTTPException import
from backend.models import nlp

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "🚀 Personal Finance Chatbot Backend is running!"}

@app.post("/chat")
async def chat(user_message: dict):
    message = user_message.get("message", "")
    if not message:
        raise HTTPException(status_code=400, detail="Message is required")
    
    response = nlp.chat_with_ibm(message)
    return {"reply": response}
