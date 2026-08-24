from sqlalchemy.orm import Mapped, relationship

from .base import Base
from .game import Game

class Publisher(Base):
    __tablename__ = "publishers"

    games : Mapped[list[Game]] = relationship(
        back_populates='publishers',
        init = False
    )