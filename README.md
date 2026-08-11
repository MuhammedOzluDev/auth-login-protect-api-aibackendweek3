# Auth Login & Protect API

A secure API built with **FastAPI** and **Supabase Auth**. It handles user
Sign Up, Log In, and Log Out, and protects specific endpoints using
JSON Web Tokens (JWTs) issued and verified through Supabase.


Previously (WEEK2), APIs were wide open, anyone could read or write data. This
project introduces authentication and authorization using the "trust
triangle" pattern:

1. **Client** sends email/password directly to **Supabase** (the Identity
   Provider) to sign up or log in.
2. **Supabase** validates the credentials and returns a JWT (access token).
3. The **client** sends that JWT to this backend server in the
   `Authorization: Bearer <token>` header.
4. This **server** verifies the token with Supabase before granting access
   to protected routes.


## How to run it

```bash
# 1. Create and activate a virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the server
uvicorn main:app --reload --port 8000
```

You should see `Server running and connected to Supabase` logged on startup.

Swagger UI (interactive docs) is available at: **http://localhost:8000/docs**

## API reference

| Method | Route                 | Auth required | Purpose                             |
|--------|------------------------|:--------------:|--------------------------------------|
| POST   | `/auth/signup`          | No              | Create a new user account            |
| POST   | `/auth/login`            | No              | Authenticate user & return JWT       |
| POST   | `/auth/logout`           | **Yes**          | Terminate the user session           |
| GET    | `/protected/profile`     | **Yes**          | Read private user profile data       |
| GET    | `/protected/dashboard`   | **Yes**          | Second protected route (demo)        |
| GET    | `/public/info`           | No              | Read public, unprotected data        |

**Status codes used:** `201` signup · `200` successful login/read ·
`204` logout · `400` missing/invalid input · `401` missing, invalid, or
expired token.

## Testing the flow with curl

```bash
# Sign up
curl -i -X POST http://localhost:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com", "password":"password123"}'

# Log in
curl -i -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com", "password":"password123"}'

# Public route (no token needed)
curl -i http://localhost:8000/public/info

# Protected route WITHOUT token -> 401
curl -i http://localhost:8000/protected/profile

# Protected route WITH token -> 200
curl -i http://localhost:8000/protected/profile \
  -H "Authorization: Bearer <PASTE_ACCESS_TOKEN_HERE>"

# Logout
curl -i -X POST http://localhost:8000/auth/logout \
  -H "Authorization: Bearer <PASTE_ACCESS_TOKEN_HERE>"
```

## Testing in Swagger UI

1. Go to `http://localhost:8000/docs`.
2. Call `/auth/signup` then `/auth/login` via "Try it out" and copy the
   `access_token` from the response.
3. Click the **Authorize** 🔒 button at the top right, paste the token, and
   confirm.
4. Now "Try it out" on `/protected/profile` — it should return `200` with
   your user data.
d
![Swagger UI](screenshot.png.png)
