from datetime import datetime , timezone

from sqlalchemy import DateTime , String , Boolean , Text , ForeignKey

from sqlalchemy.orm import Mapped , mapped_column , relationship

from app.core.database import Base

class Notification(Base):
    __tablename__ = "notifications"

    id : Mapped[int] = mapped_column(
        primary_key = True,
        index = True
    )

    user_id : Mapped[int] = mapped_column(
        ForeignKey("users.id" , ondelete = "CASCADE"),
        nullable = False
    )

    package_id : Mapped[int] = mapped_column(
        ForeignKey("packages.id" , ondelete = "SET NULL"),
        nullable = True
    )

    title : Mapped[str] = mapped_column(
        String(150),
        nullable = False
    )

    message : Mapped[str] = mapped_column(
        Text,
        nullable = False
    )

    type : Mapped[str] = mapped_column(
        String(50),
        nullable = False
    )

    is_read : Mapped[bool] = mapped_column(
        Boolean,
        default = False,
        nullable = False
    )

    created_at : Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        default = lambda : datetime.now(timezone.utc),
        nullable = False
    )

    read_at : Mapped[DateTime] = mapped_column(
        DateTime(timezone = True),
        nullable = True
    )

    user = relationship("User" , back_populates = "notifications")
    package = relationship("Package" , back_populates = "notifications")

