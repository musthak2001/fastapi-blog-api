
from fastapi import FastAPI,Depends,status,Response,HTTPException
from blog import schemas,database,models
from sqlalchemy.orm import Session
from typing import Optional

from blog.database import SessionLocal

app = FastAPI()


# Create tables
models.Base.metadata.create_all(bind=database.engine)

# Dependency to get DB session
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 1. Create
@app.post("/blog",status_code=status.HTTP_201_CREATED)
def create(blog: schemas.Blog, db: Session = Depends(get_db)):
    new_blog = models.Blog(title=blog.title, body=blog.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


# 2. List all
@app.get("/blog")
def get_data(db: Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs


# 3. Get one
@app.get("/blog/{id}",status_code=200,response_model=schemas.ShowBlog)
def single_blog(id:int,response : Response ,db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detail' :f'Blog with the {id} doesnot found'}

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {id} not found"
        )

    return blog



# 4. Update (full)
@app.put("/blog/{id}", status_code=status.HTTP_202_ACCEPTED)
def update(id: int, request: schemas.Blog, db: Session = Depends(get_db)):
    blog_dict = request.model_dump()  # or request.dict() if using older Pydantic v1
    query = db.query(models.Blog).filter(models.Blog.id == id)
    
    updated = query.update(blog_dict)
    db.commit()
    
    if updated == 0:
        raise HTTPException(status_code=404, detail="Blog not found")
    
    return {"detail": "updated successfully"}



# 5. Delete
@app.delete("/blog/{id}", status_code=status.HTTP_204_NO_CONTENT)
def destroy(id: int, db: Session = Depends(get_db)):
    blog_query = db.query(models.Blog).filter(models.Blog.id == id)
    
    if blog_query.first() is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {id} not found"
        )
    
    blog_query.delete(synchronize_session=False)
    db.commit()
    
    return None  # 204 No Content expects no response body



