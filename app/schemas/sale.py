
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.sale_item import (
    SaleItemCreate,
    SaleItemResponse
)


class SaleCreate(BaseModel):
    customer_id: int | None = None

    items: list[SaleItemCreate] = Field(min_length=1)


class SaleResponse(BaseModel):
    id: int
    invoice_number: str
    customer_id: int | None
    total_amount: Decimal
    created_at: datetime
    items: list[SaleItemResponse]

    model_config = ConfigDict(from_attributes=True)
