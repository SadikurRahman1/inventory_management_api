
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.schemas.customer import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)

import app.services.customer_service as customer_service


router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


@router.post(
    "/",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_customer(
    customer_data: CustomerCreate,
    db: AsyncSession = Depends(get_db)
):
    return await customer_service.create_customer(
        db, customer_data
    )


@router.get("/", response_model=list[CustomerResponse])
async def get_customers(
    db: AsyncSession = Depends(get_db)
):
    return await customer_service.get_customers(db)


# Customer Search by Name or Phone
@router.get("/search", response_model=list[CustomerResponse])
async def search_customer(
    name: str | None = None,
    phone: str | None = None,
    db: AsyncSession = Depends(get_db)
):
    return await customer_service.search_customers(
        db=db,
        name=name,
        phone=phone
    )


@router.get("/{customer_id}", response_model=CustomerResponse)
async def get_customer(
    customer_id: int,
    db: AsyncSession = Depends(get_db)
):
    customer = await customer_service.get_customer(
        db, customer_id
    )

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


@router.put("/{customer_id}", response_model=CustomerResponse)
async def update_customer(
    customer_id: int,
    customer_data: CustomerUpdate,
    db: AsyncSession = Depends(get_db)
):
    customer = await customer_service.update_customer(
        db, customer_id, customer_data
    )

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


@router.delete("/{customer_id}")
async def delete_customer(
    customer_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await customer_service.delete_customer(
        db, customer_id
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return {"message": "Customer deleted successfully"}

@router.get("/{customer_id}/purchase-history")
async def get_customer_purchase_history(
    customer_id: int,
    db: AsyncSession = Depends(get_db)
):
    history = await customer_service.get_customer_purchase_history(
        db, customer_id
    )

    if history is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return history
