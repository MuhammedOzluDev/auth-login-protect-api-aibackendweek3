from fastapi import APIRouter

router = APIRouter(prefix="/public", tags=["Public"])


@router.get("/info", status_code=200, summary="Read public, unprotected data")
async def public_info():
    return {"message": "Welcome stranger! This info is public."}
