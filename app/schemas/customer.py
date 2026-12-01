from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr


class CustomerCreate(BaseModel):
    name: str
    phone: str | None = None
    email: EmailStr | None = None
    address: str | None = None


class CustomerUpdate(BaseModel):
    name: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    address: str | None = None


class CustomerResponse(BaseModel):
    id: int
    name: str
    phone: str | None
    email: str | None
    address: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Individual product inside a sale
class CustomerPurchaseItem(BaseModel):
    product_id: int
    quantity: int
    unit_price: Decimal
    subtotal: Decimal

    model_config = ConfigDict(from_attributes=True)


# Individual invoice / sale
class CustomerPurchaseSale(BaseModel):
    id: int
    invoice_number: str
    total_amount: Decimal
    created_at: datetime
    items: list[CustomerPurchaseItem]

    model_config = ConfigDict(from_attributes=True)


# Complete customer purchase history
class CustomerPurchaseHistory(BaseModel):
    id: int
    name: str
    phone: str | None
    email: str | None
    total_orders: int
    total_purchase_amount: Decimal
    sales: list[CustomerPurchaseSale]

    model_config = ConfigDict(from_attributes=True)