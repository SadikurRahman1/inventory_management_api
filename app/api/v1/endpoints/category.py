from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse
)
from app.services.category_service import CategoryService


router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_category(
    data: CategoryCreate,
    db: AsyncSession = Depends(get_db)
):
    return await CategoryService.create_category(
        db,
        data.model_dump()
    )


@router.get(
    "/",
    response_model=list[CategoryResponse]
)
async def get_categories(
    db: AsyncSession = Depends(get_db)
):
    return await CategoryService.get_categories(db)


@router.get(
    "/{category_id}",
    response_model=CategoryResponse
)
async def get_category(
    category_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await CategoryService.get_category(
        db,
        category_id
    )


@router.put(
    "/{category_id}",
    response_model=CategoryResponse
)
async def update_category(
    category_id: int,
    data: CategoryUpdate,
    db: AsyncSession = Depends(get_db)
):
    return await CategoryService.update_category(
        db,
        category_id,
        data.model_dump(exclude_unset=True)
    )


@router.delete(
    "/{category_id}"
)
async def delete_category(
    category_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await CategoryService.delete_category(
        db,
        category_id
    )