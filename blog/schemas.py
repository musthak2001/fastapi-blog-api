from pydantic import BaseModel

#blog model
class Blog(BaseModel):
    title : str
    body : str

#RETREVE
class ShowBlog(Blog):
    pass