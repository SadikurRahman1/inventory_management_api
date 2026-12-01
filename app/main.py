from fastapi import FastAPI
from app.core.config import settings

from app.api.v1.endpoints.category import router as category_router
from app.api.v1.endpoints.product import router as product_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)

app.include_router(category_router, prefix="/api/v1")
app.include_router(product_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "message": "Inventory Management API is running",
        "version": settings.APP_VERSION
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}