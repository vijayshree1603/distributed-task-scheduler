from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

workers = {}

class Worker(BaseModel):
    worker_id: str

@app.get("/")
def home():
    return {"message": "Master Server Running"}

@app.post("/register")
def register_worker(worker: Worker):
    workers[worker.worker_id] = "ACTIVE"

    return {
        "message": f"Worker {worker.worker_id} registered successfully"
    }

@app.get("/workers")
def get_workers():
    return workers