
from sqlalchemy import String, Float, Integer, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Sale(Base):

    __tablename__ = "sales"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    product_name: Mapped[str] = mapped_column(
        String(120),
        nullable=False
    )

    category: Mapped[str] = mapped_column(
        String(80),
        nullable=False
    )

    price: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    discount_percent: Mapped[float] = mapped_column(
        Float,
        default=0
    )

    rating: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    stock: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    units_sold: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    created_at = mapped_column(
        DateTime,
        server_default=func.now()
    )
