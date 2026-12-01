
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.customer import Customer
from app.schemas.customer import CustomerCreate, CustomerUpdate


async def create_customer(
    db: AsyncSession,
    customer_data: CustomerCreate
):
    customer = Customer(**customer_data.model_dump())

    db.add(customer)
    await db.commit()
    await db.refresh(customer)

    return customer


async def get_customers(db: AsyncSession):
    result = await db.execute(
        select(Customer).order_by(Customer.id.desc())
    )
    return result.scalars().all()


async def get_customer(db: AsyncSession, customer_id: int):
    result = await db.execute(
        select(Customer).where(Customer.id == customer_id)
    )
    return result.scalar_one_or_none()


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


async def delete_customer(db: AsyncSession, customer_id: int):
    customer = await get_customer(db, customer_id)

    if customer is None:
        return None

    await db.delete(customer)
    await db.commit()

    return True
