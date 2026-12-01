
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)
from app.services.product_service import ProductService


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


# Create Product
@router.post(
    "/",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_product(
    data: ProductCreate,
    db: AsyncSession = Depends(get_db)
):
    return await ProductService.create_product(
        db,
        data.model_dump()
    )


# Get All Active Products
@router.get(
    "/",
    response_model=list[ProductResponse]
)
async def get_products(
    db: AsyncSession = Depends(get_db)
):
    return await ProductService.get_products(db)


# Search Active Products
@router.get(
    "/search",
    response_model=list[ProductResponse]
)
async def search_products(
    keyword: str,
    db: AsyncSession = Depends(get_db)
):
    return await ProductService.search_products(
        db, keyword
    )


# Get Product By SKU
@router.get(
    "/sku/{sku}",
    response_model=ProductResponse
)
async def get_product_by_sku(
    sku: str,
    db: AsyncSession = Depends(get_db)
):
    return await ProductService.get_product_by_sku(
        db, sku
    )


# Get Product By Barcode
@router.get(
    "/barcode/{barcode}",
    response_model=ProductResponse
)
async def get_product_by_barcode(
    barcode: str,
    db: AsyncSession = Depends(get_db)
):
    return await ProductService.get_product_by_barcode(
        db, barcode
    )


# Get Single Product
@router.get(
    "/{product_id}",
    response_model=ProductResponse
)
async def get_product(
    product_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await ProductService.get_product(
        db, product_id
    )


# Update Product
@router.put(
    "/{product_id}",
    response_model=ProductResponse
)
async def update_product(
    product_id: int,
    data: ProductUpdate,
    db: AsyncSession = Depends(get_db)
):
    return await ProductService.update_product(
        db,
        product_id,
        data.model_dump(exclude_unset=True)
    )


# Soft Delete Product
@router.delete(
    "/{product_id}",
    status_code=status.HTTP_200_OK
)
async def delete_product(
    product_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await ProductService.delete_product(
        db, product_id
    )
