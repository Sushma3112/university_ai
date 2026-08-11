from fastapi import APIRouter
from pydantic import BaseModel
from app.auth import create_token

router = APIRouter()


class LoginRequest(BaseModel):
    username: str
    password: str


@router.post("/login")
def login(request: LoginRequest):

    if request.username == "student" and request.password == "1234":

        token = create_token(request.username)

        return {
            "access_token": token,
            "token_type": "bearer"
        }

    return {
        "message": "Invalid username or password"
    }