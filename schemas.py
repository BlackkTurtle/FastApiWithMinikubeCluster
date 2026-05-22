
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class UserCreate(BaseModel):
    username: str
    email: str

class UserResponse(UserCreate):
    id: int
    class Config:
        from_attributes = True

class CommentCreate(BaseModel):
    text: str
    user_id: int

class CommentResponse(CommentCreate):
    id: int
    post_id: int
    created_at: datetime
    class Config:
        from_attributes = True

class PostCreate(BaseModel):
    title: str
    content: str
    user_id: int

class PostResponse(PostCreate):
    id: int
    created_at: datetime
    comments: List[CommentResponse] = []
    class Config:
        from_attributes = True