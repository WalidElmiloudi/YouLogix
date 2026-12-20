from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import (
    String,
    DateTime,
    ForeignKey,
    Numeric,
    Text
)
from sqlalchemy.orm import Mapped, mapped_column , relationship

from app.core.database import Base


class Package(Base):
    __tablename__ = "packages"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    tracking_number: Mapped[str] = mapped_column(
        String(50),
        unique = True,
        nullable = False,
        index = True
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable = False
    )

    weight: Mapped[Decimal] = mapped_column(
        Numeric(10,2),
        nullable = False
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default = "created",
        nullable = False
    )

    priority: Mapped[str] = mapped_column(
        String(20),
        default = "normal",
        nullable = False
    )

    sender_id: Mapped[int] = mapped_column(
        ForeignKey("senders.id"),
        nullable = False
    )

    recipient_id: Mapped[int] = mapped_column(
        ForeignKey("recipients.id"),
        nullable = False
    )

    area_id: Mapped[int] = mapped_column(
        ForeignKey("areas.id"),
        nullable = False
    )

    destination_address : Mapped[str] = mapped_column(
        String(255),
        nullable = False
    )

    destination_city: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda : datetime.now(timezone.utc),
        nullable=False
    )

    sender = relationship("Sender",back_populates="packages")
    recipient = relationship("Recipient",back_populates="packages")
    area = relationship("Area",back_populates="packages")
    history_status = relationship("HistoryStatus",back_populates="package")
    delivery_assignment = relationship("DeliveryAssignment",back_populates="package")
    notifications = relationship("Notification",back_populates="package")
