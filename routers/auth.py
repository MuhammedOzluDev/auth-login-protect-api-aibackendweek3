from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from dependencies import get_current_user
from supabase_client import supabase

router = APIRouter(prefix="/auth", tags=["Auth"])


class AuthRequest(BaseModel):
    # Plain str (not EmailStr) so an empty/missing value falls through to our
    # own 400 check below instead of FastAPI's default 422 response.
    email: str = ""
    password: str = ""


@router.post("/signup", status_code=201, summary="Create a new user account")
async def signup(payload: AuthRequest):
    if not payload.email or not payload.password:
        raise HTTPException(status_code=400, detail="Email and password are required")

    try:
        result = supabase.auth.sign_up(
            {"email": payload.email, "password": payload.password}
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    if result.user is None:
        raise HTTPException(status_code=400, detail="Sign up failed")

    return {"user": result.user}


@router.post("/login", status_code=200, summary="Authenticate user & return JWT")
async def login(payload: AuthRequest):
    if not payload.email or not payload.password:
        raise HTTPException(status_code=400, detail="Email and password are required")

    try:
        result = supabase.auth.sign_in_with_password(
            {"email": payload.email, "password": payload.password}
        )
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid login credentials")

    if result.session is None:
        raise HTTPException(status_code=401, detail="Invalid login credentials")

    return {
        "access_token": result.session.access_token,
        "refresh_token": result.session.refresh_token,
        "user": result.user,
    }


@router.post("/logout", status_code=204, summary="Terminate the user session")
async def logout(current: dict = Depends(get_current_user)):
    try:
        supabase.auth.sign_out()
    except Exception:
        # Even if Supabase sign-out call fails (e.g. token already expired),
        # we still terminate the session on the client side.
        pass
    return
