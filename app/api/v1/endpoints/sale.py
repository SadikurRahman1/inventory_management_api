
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.schemas.sale import (
    SaleCreate,
    SaleResponse
)

from app.services import sale as sale_service


router = APIRouter(
    prefix="/sales",
    tags=["Sales"]
)


# Create Sale
@router.post("/", response_model=SaleResponse, status_code=201)
async def create_sale(
    sale_data: SaleCreate,
    db: AsyncSession = Depends(get_db)
):
    return await sale_service.create_sale(
        db,
        sale_data
    )


# Get All Sales
@router.get("/", response_model=list[SaleResponse])
async def get_sales(
    db: AsyncSession = Depends(get_db)
):
    return await sale_service.get_sales(db)


# Get Sale By ID
@router.get("/{sale_id}", response_model=SaleResponse)
async def get_sale(
    sale_id: int,
    db: AsyncSession = Depends(get_db)
):
    sale = await sale_service.get_sale(
        db,
        sale_id
    )

    if sale is None:
        raise HTTPException(
            status_code=404,
            detail="Sale not found"
        )

    return sale


# Get Sale By Invoice Number
@router.get("/invoice/{invoice_number}", response_model=SaleResponse)
async def get_sale_by_invoice(
    invoice_number: str,
    db: AsyncSession = Depends(get_db)
):
    sale = await sale_service.get_sale_by_invoice(
        db,
        invoice_number
    )

    if sale is None:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    return sale
