from fastapi import FastAPI

from routers import auth, public, protected

app = FastAPI(
    title="Auth Login & Protect API",
    description=(
        "A secure API built with FastAPI + Supabase Auth. "
        "Handles Sign Up, Log In, Log Out, and route protection using JWTs."
    ),
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(public.router)
app.include_router(protected.router)


@app.on_event("startup")
async def startup_event():
    # Importing here (instead of at module load) means a bad/missing .env
    # raises a clear error only once the app actually tries to start.
    from supabase_client import supabase  # noqa: F401

    print("Server running and connected to Supabase")


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Auth Login & Protect API is running.",
        "docs": "/docs",
    }
