from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from sqlmodel import Session, select
from app.db import engine
from app.models import User
from app.security import verify_password

router = APIRouter(prefix="/auth", tags=["auth"])

class LoginIn(BaseModel):
    username: str
    password: str

@router.post('/login')
def login(data: LoginIn):
    with Session(engine) as s:
        u=s.exec(select(User).where(User.username==data.username)).first()
        if not u or not verify_password(data.password, u.password_hash):
            raise HTTPException(401,"Invalid credentials")
        return {"user_id":u.id,"role":u.role}
