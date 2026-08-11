from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from supabase_client import supabase

# auto_error=False lets us return our own custom 401 payload
# instead of FastAPI's default "Not authenticated" response.
bearer_scheme = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
) -> dict:
    """
    Reusable dependency ("middleware") that:
      1. Extracts the bearer token from the Authorization header.
      2. Verifies it against Supabase.
      3. Returns the verified user + token, or raises 401.
    Apply this to any route with `current=Depends(get_current_user)`.
    """
    if credentials is None or not credentials.credentials:
        raise HTTPException(status_code=401, detail="Access token required")

    token = credentials.credentials

    try:
        user_response = supabase.auth.get_user(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = getattr(user_response, "user", None)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    return {"user": user, "token": token}
