from typing import List, Optional
from sqlalchemy.orm import Session

from repositories.estrategia_repository import EstrategiaRepository
from models.estrategia import Estrategia
from dto.estrategia_dto import EstrategiaCreateDTO
from config.logging_config import logger


class EstrategiaService:
    def __init__(self, session: Session):
        self._repo = EstrategiaRepository(session)

    def criar(self, dto: EstrategiaCreateDTO) -> Estrategia:
        existente = self._repo.get_by_nome(dto.nome)
        if existente:
            return existente
        estrategia = Estrategia(**dto.model_dump())
        result = self._repo.create(estrategia)
        logger.info(f"Estratégia criada: {result.nome}")
        return result

    def listar(self) -> List[Estrategia]:
        return self._repo.get_all()

    def buscar_por_id(self, id: int) -> Optional[Estrategia]:
        return self._repo.get_by_id(id)

    def deletar(self, id: int) -> bool:
        obj = self._repo.get_by_id(id)
        if not obj:
            return False
        self._repo.delete(obj)
        return True
