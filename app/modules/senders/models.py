from datetime import datetime , timezone

from sqlalchemy import String , DateTime , ForeignKey
from  sqlalchemy.orm import Mapped , mapped_column , relationship

from app.core.database import Base

class Sender(Base):
    __tablename__ = "senders"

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

    user_id : Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique = True ,
        nullable = False
    )

    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone = True),
        default = lambda : datetime.now(timezone.utc),
        nullable = False
    )

    user = relationship("User" , back_populates="sender")
    packages = relationship("Package" , back_populates = "sender")
