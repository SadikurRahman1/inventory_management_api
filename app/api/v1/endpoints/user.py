
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.user import (
    UserCreate,
    UserUpdate,
    UserResponse
)

from app.services.user_service import (
    create_user,
    get_all_users,
    get_user_by_id,
    update_user,
    deactivate_user
)


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# Create User
@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_user_endpoint(
    user_data: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    try:
        return await create_user(db, user_data)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# Get All Users
@router.get(
    "/",
    response_model=list[UserResponse]
)
async def get_users(
    db: AsyncSession = Depends(get_db)
):
    return await get_all_users(db)


# Get Single User
@router.get(
    "/{user_id}",
    response_model=UserResponse
)
async def get_user(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    user = await get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# Update User
@router.patch(
    "/{user_id}",
    response_model=UserResponse
)
async def update_user_endpoint(
    user_id: int,
    user_data: UserUpdate,
    db: AsyncSession = Depends(get_db)
):
    try:
        user = await update_user(db, user_id, user_data)

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        return user

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# Deactivate User
@router.patch(
    "/{user_id}/deactivate",
    response_model=UserResponse
)
async def deactivate_user_endpoint(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    user = await deactivate_user(db, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user
