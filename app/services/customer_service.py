
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.customer import Customer
from app.models.sale import Sale
from app.schemas.customer import CustomerCreate, CustomerUpdate


# Create Customer
async def create_customer(
    db: AsyncSession,
    customer_data: CustomerCreate
):
    customer = Customer(**customer_data.model_dump())

    db.add(customer)
    await db.commit()
    await db.refresh(customer)

    return customer


# Get All Customers
async def get_customers(db: AsyncSession):
    result = await db.execute(
        select(Customer).order_by(Customer.id.desc())
    )
    return result.scalars().all()


# Search Customers
async def search_customers(
    db: AsyncSession,
    name: str | None = None,
    phone: str | None = None
):
    query = select(Customer)

    if name:
        query = query.where(
            Customer.name.ilike(f"%{name}%")
        )

    if phone:
        query = query.where(
            Customer.phone.ilike(f"%{phone}%")
        )

    query = query.order_by(Customer.id.desc())

    result = await db.execute(query)

    return result.scalars().all()


# Get Single Customer
async def get_customer(
    db: AsyncSession,
    customer_id: int
):
    result = await db.execute(
        select(Customer).where(
            Customer.id == customer_id
        )
    )
    return result.scalar_one_or_none()


# Update Customer
async def update_customer(
    db: AsyncSession,
    customer_id: int,
    customer_data: CustomerUpdate
):
    customer = await get_customer(db, customer_id)

    if customer is None:
        return None

    update_data = customer_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(customer, key, value)

    await db.commit()
    await db.refresh(customer)

    return customer


# Delete Customer
async def delete_customer(
    db: AsyncSession,
    customer_id: int
):
    customer = await get_customer(db, customer_id)

    if customer is None:
        return None

    await db.delete(customer)
    await db.commit()

    return True


# Get Customer Purchase History
async def get_customer_purchase_history(
    db: AsyncSession,
    customer_id: int
):
    result = await db.execute(
        select(Customer)
        .options(
            selectinload(Customer.sales)
            .selectinload(Sale.items)
        )
        .where(Customer.id == customer_id)
    )

    customer = result.scalar_one_or_none()

    if customer is None:
        return None

    # Sort sales by latest first
    sales = sorted(
        customer.sales,
        key=lambda sale: sale.created_at,
        reverse=True
    )

    # Calculate total purchase amount
    total_purchase_amount = sum(
        (sale.total_amount or 0 for sale in sales),
        start=0
    )

    return {
        "id": customer.id,
        "name": customer.name,
        "phone": customer.phone,
        "email": customer.email,
        "total_orders": len(sales),
        "total_purchase_amount": total_purchase_amount,
        "sales": sales
    }
