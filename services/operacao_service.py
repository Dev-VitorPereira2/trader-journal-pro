from typing import List, Optional
from sqlalchemy.orm import Session

from repositories.operacao_repository import OperacaoRepository
from models.operacao import Operacao
from dto.operacao_dto import OperacaoCreateDTO, OperacaoUpdateDTO, OperacaoFilterDTO
from config.logging_config import logger


class OperacaoService:
    def __init__(self, session: Session):
        self._repo = OperacaoRepository(session)

    def criar_operacao(self, dto: OperacaoCreateDTO) -> Operacao:
        operacao = Operacao(**dto.model_dump())
        result = self._repo.create(operacao)
        logger.info(f"Operação criada: id={result.id} ativo={result.ativo}")
        return result

    def atualizar_operacao(self, dto: OperacaoUpdateDTO) -> Optional[Operacao]:
        operacao = self._repo.get_by_id(dto.id)
        if not operacao:
            logger.warning(f"Operação não encontrada para update: id={dto.id}")
            return None
        data = dto.model_dump(exclude={"id"})
        for key, value in data.items():
            setattr(operacao, key, value)
        result = self._repo.update(operacao)
        logger.info(f"Operação atualizada: id={result.id}")
        return result

    def deletar_operacao(self, operacao_id: int) -> bool:
        operacao = self._repo.get_by_id(operacao_id)
        if not operacao:
            return False
        self._repo.delete(operacao)
        logger.info(f"Operação deletada: id={operacao_id}")
        return True

    def buscar_por_id(self, operacao_id: int) -> Optional[Operacao]:
        return self._repo.get_by_id_with_relations(operacao_id)

    def listar_todas(self) -> List[Operacao]:
        return self._repo.get_all_with_relations()

    def filtrar(self, filtros: OperacaoFilterDTO) -> List[Operacao]:
        return self._repo.filter(filtros)

    def resultado_total(self) -> float:
        return self._repo.get_resultado_total()
