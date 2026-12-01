from fastapi import FastAPI
from app.core.config import settings

from app.api.v1.endpoints.category import router as category_router
from app.api.v1.endpoints.product import router as product_router
from app.api.v1.endpoints.customer import router as customer_router
from app.api.v1.endpoints.sale import router as sale_router
from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.user import router as user_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)

app.include_router(category_router, prefix="/api/v1")
app.include_router(product_router, prefix="/api/v1")
app.include_router(customer_router, prefix="/api/v1")
app.include_router(sale_router, prefix="/api/v1")
app.include_router(user_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "message": "Inventory Management API is running",
        "version": settings.APP_VERSION
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}