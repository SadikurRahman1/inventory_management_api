
from sqlalchemy import (
    Column, Integer, String, ForeignKey,
    Numeric, DateTime
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.models.base import Base


class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)

    invoice_number = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=True
    )

    total_amount = Column(
        Numeric(12, 2),
        nullable=False,
        default=0
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    # Sale belongs to one Customer
    customer = relationship(
        "Customer",
        back_populates="sales"
    )

    # One Sale can have many Sale Items
    items = relationship(
        "SaleItem",
        back_populates="sale",
        cascade="all, delete-orphan"
    )
