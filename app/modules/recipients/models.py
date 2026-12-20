from datetime import datetime , timezone

from sqlalchemy import String , DateTime , ForeignKey
from sqlalchemy.orm import Mapped , mapped_column , relationship

from app.core.database import Base

class Recipient(Base):
    __tablename__ = "recipients"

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

    email : Mapped[str] = mapped_column(
        String(255),
        unique = True,
        nullable = False
    )

    phone : Mapped[str] = mapped_column(
        String(20),
        nullable = False
    )

    address : Mapped[str] = mapped_column(
        String(255),
        nullable = False
    )

    city : Mapped[str] = mapped_column(
        String(100),
        nullable = False
    )

    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone = True),
        default = lambda : datetime.now(timezone.utc),
        nullable = False
    )

    user_id : Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique = True,
        nullable = False
    )

    user = relationship("User",back_populates = "recipient")
    packages = relationship("Package" , back_populates = "recipient")
