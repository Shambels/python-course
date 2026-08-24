from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .publisher import Publisher


class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    publisher_id: Mapped[int] = mapped_column(ForeignKey("publishers.id"))

    publisher: Mapped[Publisher] = relationship(back_populates="games")

    def __repr__(self) -> str:
        return f"Game(id={self.id!r}, name={self.name!r})"
