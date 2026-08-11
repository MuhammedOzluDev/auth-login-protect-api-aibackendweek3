from fastapi import APIRouter, Depends

from dependencies import get_current_user

router = APIRouter(prefix="/protected", tags=["Protected"])


@router.get("/profile", status_code=200, summary="Read private user profile data")
async def profile(current: dict = Depends(get_current_user)):
    user = current["user"]
    return {
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at,
    }


@router.get("/dashboard", status_code=200, summary="Second protected route (Stage 4 checkpoint)")
async def dashboard(current: dict = Depends(get_current_user)):
    user = current["user"]
    return {"message": f"Welcome to your dashboard, {user.email}!"}
