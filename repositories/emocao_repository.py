from typing import Optional
from sqlalchemy.orm import Session
from repositories.base_repository import BaseRepository
from models.emocao import Emocao


class EmocaoRepository(BaseRepository[Emocao]):
    def __init__(self, session: Session):
        super().__init__(Emocao, session)

    def get_by_nome(self, nome: str) -> Optional[Emocao]:
        return self.session.query(Emocao).filter(Emocao.nome == nome).first()
