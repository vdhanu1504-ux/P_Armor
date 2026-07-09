from fastapi import APIRouter

router = APIRouter(prefix="/simulator", tags=["simulator"])

@router.get("/ping")
def ping():
    return {"message": "simulator ready"}