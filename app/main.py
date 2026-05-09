from fastapi import FastAPI
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from app.api.routes import router

app = FastAPI()

# ✅ Middleware (must be after app initialization)
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["*"]   # allow all hosts (dev mode)
)

# ✅ Root endpoint
@app.get("/")
def home():
    return {"status": "Aamish AI Server Running 🚀"}

# ✅ Include routes
app.include_router(router)