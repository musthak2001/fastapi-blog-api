from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class Blog(BaseModel):
    title : str
    body : str

@app.post("/blog")
def create(blog: Blog):
    return {
        "data": f"creating blog with title '{blog.title}' and body '{blog.body}'"
    }
