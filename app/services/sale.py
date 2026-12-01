
from decimal import Decimal
from uuid import uuid4

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.sale import Sale
from app.models.sale_item import SaleItem
from app.models.product import Product
from app.models.customer import Customer

from app.schemas.sale import SaleCreate


async def create_sale(
    db: AsyncSession,
    sale_data: SaleCreate
):
    try:
        # Check Customer
        if sale_data.customer_id is not None:
            customer_result = await db.execute(
                select(Customer).where(
                    Customer.id == sale_data.customer_id
                )
            )

            customer = customer_result.scalar_one_or_none()

            if customer is None:
                raise HTTPException(
                    status_code=404,
                    detail="Customer not found"
                )

        # Create Invoice
        sale = Sale(
            invoice_number=f"INV-{uuid4().hex[:12].upper()}",
            customer_id=sale_data.customer_id,
            total_amount=Decimal("0.00")
        )

        db.add(sale)
        await db.flush()

        total_amount = Decimal("0.00")

        # Process Sale Items
        for item_data in sale_data.items:

            product_result = await db.execute(
                select(Product)
                .where(Product.id == item_data.product_id)
                .with_for_update()
            )

            product = product_result.scalar_one_or_none()

            if product is None:
                raise HTTPException(
                    status_code=404,
                    detail=f"Product ID {item_data.product_id} not found"
                )

            if product.stock_quantity < item_data.quantity:
                raise HTTPException(
                    status_code=400,
                    detail=f"Insufficient stock for {product.name}"
                )

            # Calculate Price
            unit_price = Decimal(str(product.selling_price))

            subtotal = unit_price * item_data.quantity

            # Reduce Stock
            product.stock_quantity -= item_data.quantity

            # Create Sale Item
            sale_item = SaleItem(
                sale_id=sale.id,
                product_id=product.id,
                quantity=item_data.quantity,
                unit_price=unit_price,
                subtotal=subtotal
            )

            db.add(sale_item)

            total_amount += subtotal

        # Update Invoice Total
        sale.total_amount = total_amount

        await db.commit()

        # Load Sale with Items
        result = await db.execute(
            select(Sale)
            .options(selectinload(Sale.items))
            .where(Sale.id == sale.id)
        )

        return result.scalar_one()

    except Exception:
        await db.rollback()
        raise


async def get_sales(db: AsyncSession):
    result = await db.execute(
        select(Sale)
        .options(selectinload(Sale.items))
        .order_by(Sale.id.desc())
    )

    return result.scalars().all()


async def get_sale(
    db: AsyncSession,
    sale_id: int
):
    result = await db.execute(
        select(Sale)
        .options(selectinload(Sale.items))
        .where(Sale.id == sale_id)
    )

    return result.scalar_one_or_none()


async def get_sale_by_invoice(
    db: AsyncSession,
    invoice_number: str
):
    result = await db.execute(
        select(Sale)
        .options(selectinload(Sale.items))
        .where(Sale.invoice_number == invoice_number)
    )

    return result.scalar_one_or_none()
