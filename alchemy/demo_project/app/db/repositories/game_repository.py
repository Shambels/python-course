from sqlalchemy import select
from sqlalchemy.orm import Session
from alchemy.demo_project.app.db.repositories.base_repository import BaseRepository
from models import Game

class GameRepository(BaseRepository):
	def __init__(self):
		super().__init__()


	def add(self, game: Game) -> Game:
		self.__session.add(game)


	def get_all(self) -> list[Game]:
		stmt = select(Game)
		return self.__session.scalars(stmt).all()

        
	def find(self, id) -> Game | None:
		stmt = select(Game).where(Game.id == id)
		return self.__session.scalar(stmt)