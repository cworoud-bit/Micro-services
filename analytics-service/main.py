from fastapi import FastAPI

app = FastAPI(title="Analytics Service")

@app.get("/")
def read_root():
    return {"status": "Analytics Service is running"}

@app.get("/analytics/trends")
def get_trends():
    return {"trends": ["Course A is popular", "High completion rate in Python course"]}