from fastapi import FastAPI
from pydantic import BaseModel
import redis
import json
import os

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0)

class Item(BaseModel):
    id: int
    payload: dict

app = FastAPI(title="Data Pipeline Producer")

@app.post("/enqueue")
def enqueue(item: Item):
    r.lpush("items", json.dumps(item.dict()))
    return {"status": "queued", "id": item.id}
