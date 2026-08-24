from sqlalchemy import select

from ..models import Game
from .base_repository import BaseRepository


class GameRepository(BaseRepository[Game]):
    model = Game

    def find_by_name(self, name: str) -> Game | None:
        stmt = select(Game).where(Game.name == name)
        return self._session.scalar(stmt)
