from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class System(Base):
    __tablename__ = "systems"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    environment: Mapped[str] = mapped_column(String(50))
    status: Mapped[str] = mapped_column(String(50))
    owner: Mapped[str] = mapped_column(String(100))
    version: Mapped[str] = mapped_column(String(50))