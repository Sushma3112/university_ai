from fastapi import FastAPI
from app.routers import auth, chat

app = FastAPI(
    title="University AI Assistant"
)

app.include_router(
    auth.router,
    prefix="/auth",
    tags=["Authentication"]
)

app.include_router(
    chat.router,
    prefix="/chat",
    tags=["Chat"]
)


@app.get("/")
def home():
    return {
        "message": "University AI Assistant is running"
    }