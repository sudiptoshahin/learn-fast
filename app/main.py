from fastapi import FastAPI
from app import models
from app.database import engine
from passlib.context import CryptContext
from app.routers import user, post, auth, vote
from config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
models.Base.metadata.create_all(bind=engine)


app = FastAPI()


# ===== Attach rotuers to the app =========
app.include_router(user.router)
app.include_router(post.router)
app.include_router(auth.router)
app.include_router(vote.router)

# ======================================= #


# ===== Path Operation ================
@app.get('/')
async def root():
    return {'message': 'Hello world. Welcome to my API'}

# 07:14