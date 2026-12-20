from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from app.modules.auth.router import router as auth_router
from app.modules.users.router import router as users_router
from app.modules.senders.router import router as senders_router
from app.modules.recipients.router import router as recipients_router
from app.modules.deliverymen.router import router as deliverymen_router
from app.modules.areas.router import router as areas_router
from app.modules.packages.router import router as packages_router
from app.modules.history.router import router as history_router
from app.modules.assignments.router import router as assignments_router
from app.modules.notifications.router import router as notifications_router

from app.core.config import settings
from app.core.logging import setup_logging
from app.core.exception_handlers import register_exception_handlers

setup_logging()

app = FastAPI(
    title = settings.APP_NAME,
    description = "YouLogix API for delivery management",
    version = "1.0.0",
    docs_url = "/docs",
    redoc_url = "/redoc",
    openapi_url = "/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)

@app.get("/",tags=["Root"])
def root():
    return {
        "message" : "Welcome to YouLogics API",
        "status" : "running",
        "docs" : "/docs"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "YouExpress API"
    }

app.include_router(auth_router,prefix = settings.API_V1_PREFIX)
app.include_router(users_router,prefix = settings.API_V1_PREFIX)
app.include_router(senders_router,prefix = settings.API_V1_PREFIX)
app.include_router(recipients_router,prefix = settings.API_V1_PREFIX)
app.include_router(deliverymen_router,prefix = settings.API_V1_PREFIX)
app.include_router(areas_router,prefix = settings.API_V1_PREFIX)
app.include_router(packages_router,prefix = settings.API_V1_PREFIX)
app.include_router(history_router,prefix = settings.API_V1_PREFIX)
app.include_router(assignments_router,prefix = settings.API_V1_PREFIX)
app.include_router(notifications_router,prefix = settings.API_V1_PREFIX)