import os
from fastapi import FastAPI
from fastapi.responses import JSONResponse, PlainTextResponse
from redis import Redis
from rq import Queue

app = FastAPI(title="Example API", version="1.0.0")


@app.get("/", response_class=JSONResponse)
def root():
    return {"status": "ok", "service": "api", "message": "Service is up"}


@app.get("/healthz", response_class=PlainTextResponse)
def healthz():
    return "ok"


@app.post("/enqueue", response_class=JSONResponse)
def enqueue(task: str = "jobs.echo", payload: str = "hello"):
    redis_url = os.getenv("REDIS_URL", "redis://redis:6379/0")
    conn = Redis.from_url(redis_url)
    q = Queue("default", connection=conn)
    job = q.enqueue(task, payload)
    return {"enqueued": True, "job_id": job.id, "task": task}
