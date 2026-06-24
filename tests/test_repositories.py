"""
Testes dos repositórios.
"""
import pytest
from datetime import date

from repositories.operacao_repository import OperacaoRepository
from repositories.estrategia_repository import EstrategiaRepository
from repositories.emocao_repository import EmocaoRepository
from models import Operacao, Estrategia, Emocao
from dto.operacao_dto import OperacaoFilterDTO


class TestEmocaoRepository:
    def test_create_emocao(self, session):
        repo = EmocaoRepository(session)
        em = Emocao(nome="Focado")
        result = repo.create(em)
        assert result.id is not None
        assert result.nome == "Focado"

    def test_get_by_id(self, session, emocao_confiante):
        repo = EmocaoRepository(session)
        found = repo.get_by_id(emocao_confiante.id)
        assert found is not None
        assert found.nome == "Confiante"

    def test_get_by_nome(self, session, emocao_confiante):
        repo = EmocaoRepository(session)
        found = repo.get_by_nome("Confiante")
        assert found is not None
        assert found.id == emocao_confiante.id

    def test_get_by_nome_nao_existe(self, session):
        repo = EmocaoRepository(session)
        found = repo.get_by_nome("XYZ_INEXISTENTE")
        assert found is None

    def test_get_all(self, session, emocao_confiante, emocao_ansioso):
        repo = EmocaoRepository(session)
        all_em = repo.get_all()
        nomes = [e.nome for e in all_em]
        assert "Confiante" in nomes
        assert "Ansioso" in nomes

    def test_delete_emocao(self, session):
        repo = EmocaoRepository(session)
        em = Emocao(nome="Temporária")
        repo.create(em)
        em_id = em.id
        repo.delete(em)
        assert repo.get_by_id(em_id) is None


class TestEstrategiaRepository:
    def test_create_estrategia(self, session):
        repo = EstrategiaRepository(session)
        est = Estrategia(nome="Test Strategy", descricao="Test desc")
        result = repo.create(est)
        assert result.id is not None
        assert result.nome == "Test Strategy"

    def test_get_by_nome(self, session, estrategia_smc):
        repo = EstrategiaRepository(session)
        found = repo.get_by_nome("SMC")
        assert found is not None
        assert found.id == estrategia_smc.id

    def test_get_all_inclui_estrategia(self, session, estrategia_smc):
        repo = EstrategiaRepository(session)
        all_est = repo.get_all()
        nomes = [e.nome for e in all_est]
        assert "SMC" in nomes


class TestOperacaoRepository:
    def test_create_operacao(self, session, estrategia_smc, emocao_confiante):
        repo = OperacaoRepository(session)
        op = Operacao(
            data_operacao=date(2025, 3, 10),
            ativo="PETR4",
            tipo_operacao="COMPRA",
            resultado_reais=200.0,
            quantidade_contratos=100,
        )
        result = repo.create(op)
        assert result.id is not None
        assert result.ativo == "PETR4"

    def test_get_by_id(self, session, operacao_ganho):
        repo = OperacaoRepository(session)
        found = repo.get_by_id(operacao_ganho.id)
        assert found is not None
        assert found.resultado_reais == 500.0

    def test_get_all_with_relations(self, session, operacao_ganho, operacao_perda):
        repo = OperacaoRepository(session)
        ops = repo.get_all_with_relations()
        assert len(ops) >= 2

    def test_filter_por_ativo(self, session, operacao_ganho, operacao_perda):
        repo = OperacaoRepository(session)
        filtros = OperacaoFilterDTO(ativo="WINM25")
        result = repo.filter(filtros)
        assert all(op.ativo == "WINM25" for op in result)

    def test_filter_por_resultado_ganho(self, session, operacao_ganho, operacao_perda):
        repo = OperacaoRepository(session)
        filtros = OperacaoFilterDTO(tipo_resultado="ganho")
        result = repo.filter(filtros)
        assert all(op.resultado_reais > 0 for op in result)

    def test_filter_por_resultado_perda(self, session, operacao_ganho, operacao_perda):
        repo = OperacaoRepository(session)
        filtros = OperacaoFilterDTO(tipo_resultado="perda")
        result = repo.filter(filtros)
        assert all(op.resultado_reais < 0 for op in result)

    def test_get_resultado_total(self, session, operacao_ganho, operacao_perda):
        repo = OperacaoRepository(session)
        total = repo.get_resultado_total()
        assert total == pytest.approx(200.0, abs=0.01)  # 500 - 300

    def test_delete_operacao(self, session, operacao_ganho):
        repo = OperacaoRepository(session)
        op_id = operacao_ganho.id
        repo.delete(operacao_ganho)
        assert repo.get_by_id(op_id) is None
