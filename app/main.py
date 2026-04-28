from fastapi import FastAPI
from .database import Base, engine
from . import models
from .routers import tag_router,studio_router,user_router,auth,shot_router

app = FastAPI()

# Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

@app.get('/')
def root():
    return { "Data":"welcome app Post"}



app.include_router(user_router.router)
app.include_router(auth.router)
app.include_router(studio_router.router)
app.include_router(shot_router.router)
app.include_router(tag_router.router)
