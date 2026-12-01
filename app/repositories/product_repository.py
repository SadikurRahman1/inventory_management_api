
from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.product import Product


class ProductRepository:

    @staticmethod
    async def create(db: AsyncSession, data: dict):
        product = Product(**data)

        db.add(product)
        await db.commit()

        # Load category relationship
        result = await db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .where(Product.id == product.id)
        )

        return result.scalar_one()

    @staticmethod
    async def get_all(db: AsyncSession):
        result = await db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .order_by(Product.id.desc())
        )
        return result.scalars().all()

    @staticmethod
    async def get_by_id(db: AsyncSession, product_id: int):
        result = await db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .where(Product.id == product_id)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_by_sku(db: AsyncSession, sku: str):
        result = await db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .where(Product.sku == sku)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_by_barcode(db: AsyncSession, barcode: str):
        result = await db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .where(Product.barcode == barcode)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def search(db: AsyncSession, keyword: str):
        result = await db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .where(
                or_(
                    Product.name.ilike(f"%{keyword}%"),
                    Product.sku.ilike(f"%{keyword}%"),
                    Product.barcode.ilike(f"%{keyword}%")
                )
            )
            .order_by(Product.id.desc())
        )
        return result.scalars().all()

    @staticmethod
    async def update(db: AsyncSession, product: Product, data: dict):
        for key, value in data.items():
            setattr(product, key, value)

        await db.commit()

        result = await db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .where(Product.id == product.id)
        )

        return result.scalar_one()

    @staticmethod
    async def delete(db: AsyncSession, product: Product):
        await db.delete(product)
        await db.commit()
