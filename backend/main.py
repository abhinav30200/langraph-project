from fastapi import FastAPI
from pydantic import BaseModel
import asyncio
from fastapi.middleware.cors import CORSMiddleware
from agents.interview_agent import run_graph_agent



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



class ChatRequest(BaseModel):
    message:str

class FeedbackRequest(BaseModel):
    answer: str

@app.post("/chat")
async def chat(req:ChatRequest):
    reply=run_graph_agent(req.message)
    return {"reply": reply}

@app.post("/feedback")
async def feedback(req:FeedbackRequest):
    await asyncio.sleep(0.5)  # Simulate processing time
    score = min(len(req.answer) // 10, 10)

    return {
        "score": score,
        "comment": "Decent answer, but can be improved."
    }