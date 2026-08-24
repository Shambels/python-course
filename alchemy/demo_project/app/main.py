from db import Base, Session, engine
from db.repositories import GameRepository

Base.metadata.create_all(bind=engine)

with Session() as session:
    game_repo = GameRepository(session)
    for game in game_repo.get_all():
        print(game.title)
