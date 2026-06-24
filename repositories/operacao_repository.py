from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import and_, func
from datetime import date

from repositories.base_repository import BaseRepository
from models.operacao import Operacao
from dto.operacao_dto import OperacaoFilterDTO


class OperacaoRepository(BaseRepository[Operacao]):
    def __init__(self, session: Session):
        super().__init__(Operacao, session)

    def get_all_with_relations(self) -> List[Operacao]:
        return (
            self.session.query(Operacao)
            .options(joinedload(Operacao.estrategia), joinedload(Operacao.emocao))
            .order_by(Operacao.data_operacao.desc(), Operacao.id.desc())
            .all()
        )

    def get_by_id_with_relations(self, id: int) -> Optional[Operacao]:
        return (
            self.session.query(Operacao)
            .options(
                joinedload(Operacao.estrategia),
                joinedload(Operacao.emocao),
                joinedload(Operacao.uploads),
            )
            .filter(Operacao.id == id)
            .first()
        )

    def filter(self, filtros: OperacaoFilterDTO) -> List[Operacao]:
        query = self.session.query(Operacao).options(
            joinedload(Operacao.estrategia), joinedload(Operacao.emocao)
        )

        conditions = []

        if filtros.data_inicio:
            conditions.append(Operacao.data_operacao >= filtros.data_inicio)
        if filtros.data_fim:
            conditions.append(Operacao.data_operacao <= filtros.data_fim)
        if filtros.ativo:
            conditions.append(Operacao.ativo == filtros.ativo.upper())
        if filtros.estrategia_id:
            conditions.append(Operacao.estrategia_id == filtros.estrategia_id)
        if filtros.emocao_id:
            conditions.append(Operacao.emocao_id == filtros.emocao_id)
        if filtros.tipo_resultado == "ganho":
            conditions.append(Operacao.resultado_reais > 0)
        elif filtros.tipo_resultado == "perda":
            conditions.append(Operacao.resultado_reais < 0)
        elif filtros.tipo_resultado == "neutro":
            conditions.append(Operacao.resultado_reais == 0)

        if conditions:
            query = query.filter(and_(*conditions))

        return query.order_by(Operacao.data_operacao.desc()).all()

    def get_resultado_total(self) -> float:
        result = self.session.query(func.sum(Operacao.resultado_reais)).scalar()
        return result or 0.0

    def get_operacoes_por_periodo(self, data_inicio: date, data_fim: date) -> List[Operacao]:
        return (
            self.session.query(Operacao)
            .filter(
                and_(
                    Operacao.data_operacao >= data_inicio,
                    Operacao.data_operacao <= data_fim,
                )
            )
            .order_by(Operacao.data_operacao.asc())
            .all()
        )
