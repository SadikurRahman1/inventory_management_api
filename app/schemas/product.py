from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=200)
    sku: str = Field(..., min_length=1, max_length=100)
    barcode: str | None = None
    description: str | None = None

    purchase_price: Decimal = Field(default=0, ge=0)
    selling_price: Decimal = Field(..., ge=0)
    stock_quantity: int = Field(default=0, ge=0)

    category_id: int | None = None


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=200)
    barcode: str | None = None
    description: str | None = None

    purchase_price: Decimal | None = Field(default=None, ge=0)
    selling_price: Decimal | None = Field(default=None, ge=0)
    stock_quantity: int | None = Field(default=None, ge=0)

    category_id: int | None = None
    is_active: bool | None = None


# Nested Category Response
class ProductCategoryResponse(BaseModel):
    id: int
    name: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class ProductResponse(BaseModel):
    id: int
    name: str
    sku: str
    barcode: str | None
    description: str | None

    purchase_price: Decimal
    selling_price: Decimal
    stock_quantity: int

    category_id: int | None
    category: ProductCategoryResponse | None = None

    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
