from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from .database import Base, engine, get_db
from . import models, auth
from .routers import users, records

app = FastAPI(title="Record App API")

Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(records.router)

@app.post("/auth/login")
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == form.username).first()
    if not user or not auth.verify_password(form.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid email or password")

    token = auth.create_access_token(user.id)
    return {"access_token": token, "token_type": "bearer"}

@app.get("/health")
def health():
    return {"ok": True}
