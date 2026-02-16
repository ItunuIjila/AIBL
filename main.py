from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import openai
import os

app = FastAPI()

class Item(BaseModel):
    title: str
    content: str
    source: str
    url: str
    published_at: str

class Payload(BaseModel):
    items: List[Item]

@app.post("/process-content")
async def process_content(payload: Payload):
    # Placeholder response
    return {
        "stats": {
            "scanned": len(payload.items),
            "duplicates": 0,
            "surfaced": 0
        },
        "surfaced": []
    }
