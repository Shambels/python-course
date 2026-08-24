from typing import Generic, Sequence, TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models import Base

T = TypeVar("T", bound=Base)


class BaseRepository(Generic[T]):
    """Generic CRUD helper. Subclasses set `model` to a mapped class."""

    model: type[T]

    def __init__(self, session: Session):
        self._session = session

    def add(self, model: T) -> T:
        self._session.add(model)
        return model

    def get_all(self) -> Sequence[T]:
        stmt = select(self.model)
        return self._session.scalars(stmt).all()

    def find(self, id) -> T | None:
        return self._session.get(self.model, id)
