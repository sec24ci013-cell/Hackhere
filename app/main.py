from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.config import settings
from app.routes import auth, cases, upload, timeline
from app.database import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(title=settings.PROJECT_NAME, version="1.0.0", lifespan=lifespan)

app.include_router(auth.router, prefix=settings.API_V1_STR)
app.include_router(cases.router, prefix=settings.API_V1_STR)
app.include_router(upload.router, prefix=settings.API_V1_STR)
app.include_router(timeline.router, prefix=settings.API_V1_STR)

@app.get("/health", tags=["System"])
async def health_check():
    return {
        "status": "ok",
        "service": settings.PROJECT_NAME,
        "database_url": settings.MONGO_URL,
        "minio_url": settings.MINIO_URL
    }

@app.get("/", tags=["System"])
async def root():
    return {"message": f"Welcome to the {settings.PROJECT_NAME} API"}
