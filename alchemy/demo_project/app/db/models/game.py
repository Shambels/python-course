# from __future__ import annotations
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column


from .base import Base 

from typing import TYPE_CHECKING

if TYPE_CHECKING:

    from demo_project.app.db.models.publisher import Publisher




class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(primary_key=True)
    # publisher_id: Mapped[int] = mapped_column(ForeignKey())


