from fastapi import FastAPI

app = FastAPI(title="AI Tutor Service")

@app.get("/")
def read_root():
    return {"status": "AI Tutor Service is running"}

@app.post("/ai/ask")
def ask_question(question: str):
    # هنا يتم ربط منطق الـ LLM مستقبلاً
    return {"answer": f"You asked: {question}. Here is a simulated AI response."}