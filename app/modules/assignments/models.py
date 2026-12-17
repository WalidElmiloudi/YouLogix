from datetime import datetime , timezone

from sqlalchemy import String , DateTime , ForeignKey , Text
from sqlalchemy.orm import Mapped , mapped_column , relationship

from app.core.database import Base

class DeliveryAssignment(Base):
    __tablename__ = "delivery_assignments"

    id : Mapped[int] = mapped_column(
        primary_key = True,
        index = True
    )

    package_id : Mapped[int] = mapped_column(
        ForeignKey("packages.id"),
        nullable = False
    )

    deliveryman_id: Mapped[int] = mapped_column(
        ForeignKey("deliverymen.id"),
        nullable=False
    )

    status : Mapped[str] = mapped_column(
        String(30),
        nullable = False
    )

    assigned_at : Mapped[datetime] = mapped_column(
        DateTime(timezone = True),
        default = lambda : datetime.now(timezone.utc),
        nullable = False
    )

    unassigned_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    assigned_by_user_id : Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable = False
    )

    package = relationship("Package",back_populates = "delivery_assignment")
    deliveryman = relationship("Deliveryman",back_populates = "delivery_assignment")
    changed_by = relationship("User")