from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.category_repository import CategoryRepository


class CategoryService:

    @staticmethod
    async def create_category(db: AsyncSession, data: dict):
        categories = await CategoryRepository.get_all(db)

        for category in categories:
            if (
                category.is_active
                and category.name.lower() == data["name"].lower()
            ):
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Category already exists"
                )

        return await CategoryRepository.create(db, data)

    @staticmethod
    async def get_categories(db: AsyncSession):
        return await CategoryRepository.get_all(db)

    @staticmethod
    async def get_category(db: AsyncSession, category_id: int):
        category = await CategoryRepository.get_by_id(db, category_id)

        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )

        return category

    @staticmethod
    async def update_category(
        db: AsyncSession,
        category_id: int,
        data: dict
    ):
        category = await CategoryService.get_category(db, category_id)

        if "name" in data and data["name"] is not None:
            categories = await CategoryRepository.get_all(db)

            for item in categories:
                if (
                    item.id != category_id
                    and item.is_active
                    and item.name.lower() == data["name"].lower()
                ):
                    raise HTTPException(
                        status_code=status.HTTP_409_CONFLICT,
                        detail="Category name already exists"
                    )

        return await CategoryRepository.update(db, category, data)

    @staticmethod
    async def delete_category(db: AsyncSession, category_id: int):
        category = await CategoryService.get_category(db, category_id)

        if not category.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Category is already inactive"
            )

        category.is_active = False

        await db.commit()
        await db.refresh(category)

        return {
            "message": "Category deactivated successfully"
        }
