
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.product_repository import ProductRepository
from app.repositories.category_repository import CategoryRepository


class ProductService:

    @staticmethod
    async def validate_category(db: AsyncSession, category_id: int | None):

        # Category is optional
        if category_id is None:
            return

        category = await CategoryRepository.get_by_id(
            db, category_id
        )

        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )

        if not category.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot use an inactive category"
            )

    @staticmethod
    async def create_product(db: AsyncSession, data: dict):

        # Validate category
        await ProductService.validate_category(
            db, data.get("category_id")
        )

        # Check duplicate SKU
        existing_sku = await ProductRepository.get_by_sku(
            db, data["sku"]
        )

        if existing_sku:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Product SKU already exists"
            )

        # Check duplicate barcode
        barcode = data.get("barcode")

        if barcode:
            existing_barcode = await ProductRepository.get_by_barcode(
                db, barcode
            )

            if existing_barcode:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Product barcode already exists"
                )

        return await ProductRepository.create(db, data)

    @staticmethod
    async def get_products(db: AsyncSession):
        return await ProductRepository.get_all(db)

    @staticmethod
    async def get_product(db: AsyncSession, product_id: int):
        product = await ProductRepository.get_by_id(db, product_id)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        return product

    @staticmethod
    async def search_products(db: AsyncSession, keyword: str):
        return await ProductRepository.search(db, keyword)

    @staticmethod
    async def get_product_by_sku(db: AsyncSession, sku: str):
        product = await ProductRepository.get_by_sku(db, sku)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        return product

    @staticmethod
    async def get_product_by_barcode(db: AsyncSession, barcode: str):
        product = await ProductRepository.get_by_barcode(db, barcode)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        return product

    @staticmethod
    async def update_product(
        db: AsyncSession,
        product_id: int,
        data: dict
    ):
        product = await ProductService.get_product(db, product_id)

        # Validate category if provided
        if "category_id" in data:
            await ProductService.validate_category(
                db, data["category_id"]
            )

        # Check duplicate SKU
        if "sku" in data and data["sku"] != product.sku:
            existing = await ProductRepository.get_by_sku(
                db, data["sku"]
            )

            if existing:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Product SKU already exists"
                )

        # Check duplicate barcode
        if "barcode" in data and data["barcode"] != product.barcode:
            if data["barcode"]:
                existing = await ProductRepository.get_by_barcode(
                    db, data["barcode"]
                )

                if existing:
                    raise HTTPException(
                        status_code=status.HTTP_409_CONFLICT,
                        detail="Product barcode already exists"
                    )

        return await ProductRepository.update(db, product, data)

    @staticmethod
    async def delete_product(db: AsyncSession, product_id: int):
        product = await ProductService.get_product(db, product_id)

        await ProductRepository.delete(db, product)

        return {"message": "Product deleted successfully"}
