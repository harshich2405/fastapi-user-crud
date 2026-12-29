from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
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

    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True
    )
    # Stores the ID of the user associated with the task.

    user = relationship("User", back_populates="tasks") # Establishes a reference from tasks.user_id to users.id.