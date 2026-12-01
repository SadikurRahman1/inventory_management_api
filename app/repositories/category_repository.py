
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.category import Category


class CategoryRepository:

    @staticmethod
    async def create(db: AsyncSession, data: dict):
        category = Category(**data)

        db.add(category)
        await db.commit()
        await db.refresh(category)

        return category

    @staticmethod
    async def get_all(db: AsyncSession):
        result = await db.execute(
            select(Category)
            .where(Category.is_active == True)
            .order_by(Category.id.desc())
        )
        return result.scalars().all()

    @staticmethod
    async def get_by_id(db: AsyncSession, category_id: int):
        result = await db.execute(
            select(Category).where(Category.id == category_id)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def update(db: AsyncSession, category: Category, data: dict):
        for key, value in data.items():
            setattr(category, key, value)

        await db.commit()
        await db.refresh(category)

        return category
