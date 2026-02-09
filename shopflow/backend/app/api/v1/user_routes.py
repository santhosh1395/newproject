from fastapi import APIRouter

router = APIRouter()
users = []


@router.post("/")
def create_user(name: str):
    user = {"id": len(users)+1, "name": name}
    users.append(user)
    return user


@router.get("/")
def list_users():
    return users
