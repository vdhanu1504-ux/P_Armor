from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["auth"])

@router.get("/me")
def me():
    return {"username": "demo", "role": "operator"}