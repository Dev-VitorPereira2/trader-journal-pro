from typing import Optional
from sqlalchemy.orm import Session
from repositories.base_repository import BaseRepository
from models.estrategia import Estrategia


class EstrategiaRepository(BaseRepository[Estrategia]):
    def __init__(self, session: Session):
        super().__init__(Estrategia, session)

    def get_by_nome(self, nome: str) -> Optional[Estrategia]:
        return self.session.query(Estrategia).filter(Estrategia.nome == nome).first()
