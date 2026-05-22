from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, init_db
import models
import schemas

app = FastAPI(title="Blog API")

@app.on_event("startup")
def startup():
    init_db()

@app.post("/users/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(username=user.username, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users/{user_id}", response_model=schemas.UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/posts/", response_model=schemas.PostResponse)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
    db_post = models.Post(**post.dict())
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

@app.get("/posts/{post_id}", response_model=schemas.PostResponse)
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@app.post("/comments/", response_model=schemas.CommentResponse)
def create_comment(comment: schemas.CommentCreate, db: Session = Depends(get_db)):
    db_comment = models.Comment(**comment.dict())
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment


## Зібрати образ
#docker build -t fastapi-blog .

# Запустити контейнер
#docker run -p 8000:8000 -p 5432:5432 -v C:\Users\user\Desktop\ІФТКН\5курс\data:/var/lib/postgresql/data -e DATABASE_URL="postgresql://postgres@localhost:5432/fastapi_db" fastapi-blog

#docker exec -it fastapi-blog psql -U postgres -d fastapi_db


#kubectl get nodes

#kubectl exec -it fastapi-blog -- psql -U postgres -d fastapi_db

#minikube service fastapi-blog-service --url