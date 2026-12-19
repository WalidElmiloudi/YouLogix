from fastapi import FastAPI

from app.modules.auth.router import router as auth_router

from app.core.config import settings

app = FastAPI(
    title = settings.APP_NAME,
    description = "YouLogix API for delivery management",
    version = "1.0.0",
    docs_url = "/docs",
    redoc_url = "/redoc",
    openapi_url = "/openapi.json"
)

@app.get("/",tags=["Root"])
def root():
    return {
        "message" : "Welcome to YouLogics API",
        "status" : "running",
        "docs" : "/docs"
    }

app.include_router(
    auth_router,
    prefix = settings.API_V1_PREFIX
)