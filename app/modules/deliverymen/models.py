from datetime import datetime , timezone

from sqlalchemy import String , ForeignKey , DateTime
from sqlalchemy.orm import Mapped , mapped_column , relationship

from app.core.database import Base

class Deliveryman(Base) :
    __tablename__ = "deliverymen"

    id : Mapped[int] = mapped_column(
        primary_key = True,
        index = True
    )

    first_name : Mapped[str] = mapped_column(
        String(100),
        nullable = False
    )

    last_name : Mapped[str] = mapped_column(
        String(100),
        nullable = False
    )

    phone : Mapped[str] = mapped_column(
        String(20),
        nullable = False
    )

    vehicle : Mapped[str] = mapped_column(
        String(100),
        nullable = False
    )

    user_id : Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique = True,
        nullable = False
    )

    assigned_area_id : Mapped[int] = mapped_column(
        ForeignKey("areas.id"),
        nullable = False
    )

    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone = True),
        default = lambda : datetime.now(timezone.utc),
        nullable = False
    )

    user = relationship("User", back_populates = "deliveryman")
    assigned_area = relationship("Area", back_populates = "deliverymen")
    delivery_assignment = relationship("DeliveryAssignment", back_populates = "deliveryman")
