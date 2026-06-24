from typing import List, Optional
from sqlalchemy.orm import Session

from repositories.emocao_repository import EmocaoRepository
from models.emocao import Emocao
from dto.emocao_dto import EmocaoCreateDTO
from config.logging_config import logger


class EmocaoService:
    def __init__(self, session: Session):
        self._repo = EmocaoRepository(session)

    def criar(self, dto: EmocaoCreateDTO) -> Emocao:
        existente = self._repo.get_by_nome(dto.nome)
        if existente:
            return existente
        emocao = Emocao(**dto.model_dump())
        result = self._repo.create(emocao)
        logger.info(f"Emoção criada: {result.nome}")
        return result

    def listar(self) -> List[Emocao]:
        return self._repo.get_all()

    def buscar_por_id(self, id: int) -> Optional[Emocao]:
        return self._repo.get_by_id(id)
