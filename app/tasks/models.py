from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base
from datetime import date

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )   

    priority: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    deadline: Mapped[date] = mapped_column(
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )