from fastapi import FastAPI
from app.model import Question
from app.agent import ask_agent

app = FastAPI()

@app.get("/")
def root():
    return {"message": "FAQ Agent API"}

@app.post("/ask")
def ask(q: Question):

    answer = ask_agent(q.question)

    # Ensure the answer is serializable (string) for the API response
    return {
        "question": q.question,
        "answer": answer['messages'][-1].content
    }