from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

@app.get("/blog")
def index(limit=20,published:bool=True):

    
    if published:
        return {'data' : f' {limit} published blog list'}
    else:
        return {'data' : f' {limit} not published blog list'}


@app.get("/blog/unpublished")
def unpublished():
    return {'data' : 'unpublished'}

@app.get("/blog/{id}")
def show(id : int):
    return {'data'  : id }    

#model

class Blog(BaseModel):
    title : str
    body :str
    published : Optional[bool] 

#post

@app.post('/blog')
def create_blog(blog :Blog):
    return {'data' : f'blog is created  with {blog.title}'}