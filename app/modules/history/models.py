from datetime import datetime , timezone

from sqlalchemy import String , DateTime , ForeignKey , Text
from sqlalchemy.orm import Mapped , mapped_column , relationship

from app.core.database import Base

class HistoryStatus(Base):
    __tablename__ = "history_status"

    id : Mapped[int] = mapped_column(
        primary_key = True,
        index = True
    )

    package_id : Mapped[int] = mapped_column(
        ForeignKey("packages.id"),
        nullable = False
    )

    old_status : Mapped[str | None] = mapped_column(
        String(30),
        nullable = True
    )

    new_status : Mapped[str] = mapped_column(
        String(30),
        nullable = False
    )

    changed_at : Mapped[datetime] = mapped_column(
        DateTime(timezone = True),
        default = lambda : datetime.now(timezone.utc),
        nullable = False
    )

    changed_by_user_id : Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable = False
    )

    note : Mapped[str] = mapped_column(
        Text,
        nullable = True
    )

    package = relationship("Package",back_populates = "history_status")
    changed_by = relationship("User")