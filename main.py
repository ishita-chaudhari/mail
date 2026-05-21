from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from app.core.database import (
    Base,
    engine
)

from app.routers.users import router as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(user_router)

@app.get("/")
def home():

    return {
        "message": "Solar Bill API Running"
    }