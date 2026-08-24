from sqlalchemy.orm import Session


class BaseRepository:
    __session: Session
    def __init__(self, session: Session):
        self.__session = session

    def add(self, model):
        self.__session.add(model)

    def get_all(self) -> list[Game]:
            stmt = select(Game)
            return self.__session.scalars(stmt).all()
    
    def find(self, id) -> model.__class__ | None:
         pass