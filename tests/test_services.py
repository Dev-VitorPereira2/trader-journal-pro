"""
Testes da camada de serviços.
"""
import pytest
from datetime import date

from services.operacao_service import OperacaoService
from services.estrategia_service import EstrategiaService
from services.emocao_service import EmocaoService
from dto.operacao_dto import OperacaoCreateDTO, OperacaoUpdateDTO, OperacaoFilterDTO
from dto.estrategia_dto import EstrategiaCreateDTO
from dto.emocao_dto import EmocaoCreateDTO


class TestEstrategiaService:
    def test_criar_estrategia(self, session):
        service = EstrategiaService(session)
        dto = EstrategiaCreateDTO(nome="Price Action", descricao="Leitura de candles")
        result = service.criar(dto)
        assert result.id is not None
        assert result.nome == "Price Action"

    def test_criar_estrategia_duplicada_retorna_existente(self, session, estrategia_smc):
        service = EstrategiaService(session)
        dto = EstrategiaCreateDTO(nome="SMC", descricao="Duplicata")
        result = service.criar(dto)
        assert result.id == estrategia_smc.id

    def test_listar_estrategias(self, session, estrategia_smc):
        service = EstrategiaService(session)
        result = service.listar()
        assert len(result) >= 1

    def test_buscar_por_id(self, session, estrategia_smc):
        service = EstrategiaService(session)
        result = service.buscar_por_id(estrategia_smc.id)
        assert result is not None
        assert result.nome == "SMC"

    def test_deletar_estrategia(self, session):
        service = EstrategiaService(session)
        dto = EstrategiaCreateDTO(nome="Temporária")
        est = service.criar(dto)
        est_id = est.id
        success = service.deletar(est_id)
        assert success is True
        assert service.buscar_por_id(est_id) is None

    def test_deletar_estrategia_inexistente(self, session):
        service = EstrategiaService(session)
        assert service.deletar(99999) is False


class TestEmocaoService:
    def test_criar_emocao(self, session):
        service = EmocaoService(session)
        dto = EmocaoCreateDTO(nome="Calmo")
        result = service.criar(dto)
        assert result.id is not None
        assert result.nome == "Calmo"

    def test_criar_emocao_duplicada_retorna_existente(self, session, emocao_confiante):
        service = EmocaoService(session)
        dto = EmocaoCreateDTO(nome="Confiante")
        result = service.criar(dto)
        assert result.id == emocao_confiante.id

    def test_listar_emocoes(self, session, emocao_confiante, emocao_ansioso):
        service = EmocaoService(session)
        result = service.listar()
        assert len(result) >= 2


class TestOperacaoService:
    def _dto_base(self, estrategia_id=None, emocao_id=None) -> OperacaoCreateDTO:
        return OperacaoCreateDTO(
            data_operacao=date(2025, 6, 10),
            ativo="WINM25",
            tipo_operacao="COMPRA",
            estrategia_id=estrategia_id,
            emocao_id=emocao_id,
            entrada=129000.0,
            stop_loss=128700.0,
            take_profit=129600.0,
            saida=129600.0,
            resultado_reais=600.0,
            resultado_pontos=600.0,
            quantidade_contratos=1,
            seguiu_plano=True,
        )

    def test_criar_operacao(self, session, estrategia_smc, emocao_confiante):
        service = OperacaoService(session)
        dto = self._dto_base(estrategia_smc.id, emocao_confiante.id)
        result = service.criar_operacao(dto)
        assert result.id is not None
        assert result.ativo == "WINM25"
        assert result.resultado_reais == 600.0

    def test_ativo_convertido_para_uppercase(self, session):
        service = OperacaoService(session)
        dto = OperacaoCreateDTO(
            data_operacao=date(2025, 6, 10),
            ativo="petr4",
            tipo_operacao="COMPRA",
            resultado_reais=100.0,
        )
        result = service.criar_operacao(dto)
        assert result.ativo == "PETR4"

    def test_buscar_por_id(self, session, operacao_ganho):
        service = OperacaoService(session)
        result = service.buscar_por_id(operacao_ganho.id)
        assert result is not None

    def test_buscar_id_inexistente(self, session):
        service = OperacaoService(session)
        result = service.buscar_por_id(99999)
        assert result is None

    def test_listar_todas(self, session, operacao_ganho, operacao_perda):
        service = OperacaoService(session)
        result = service.listar_todas()
        assert len(result) >= 2

    def test_atualizar_operacao(self, session, operacao_ganho):
        service = OperacaoService(session)
        dto = OperacaoUpdateDTO(
            id=operacao_ganho.id,
            data_operacao=operacao_ganho.data_operacao,
            ativo="WDOK25",
            tipo_operacao="VENDA",
            resultado_reais=999.0,
        )
        updated = service.atualizar_operacao(dto)
        assert updated is not None
        assert updated.ativo == "WDOK25"
        assert updated.resultado_reais == 999.0

    def test_atualizar_id_inexistente(self, session):
        service = OperacaoService(session)
        dto = OperacaoUpdateDTO(
            id=99999,
            data_operacao=date(2025, 1, 1),
            ativo="WINM25",
            tipo_operacao="COMPRA",
        )
        result = service.atualizar_operacao(dto)
        assert result is None

    def test_deletar_operacao(self, session, estrategia_smc, emocao_confiante):
        service = OperacaoService(session)
        dto = self._dto_base(estrategia_smc.id, emocao_confiante.id)
        op = service.criar_operacao(dto)
        op_id = op.id
        success = service.deletar_operacao(op_id)
        assert success is True
        assert service.buscar_por_id(op_id) is None

    def test_deletar_id_inexistente(self, session):
        service = OperacaoService(session)
        assert service.deletar_operacao(99999) is False

    def test_filtrar_por_resultado_ganho(self, session, operacao_ganho, operacao_perda):
        service = OperacaoService(session)
        filtros = OperacaoFilterDTO(tipo_resultado="ganho")
        result = service.filtrar(filtros)
        assert all(op.resultado_reais > 0 for op in result)

    def test_resultado_total(self, session, operacao_ganho, operacao_perda):
        service = OperacaoService(session)
        total = service.resultado_total()
        assert total == pytest.approx(200.0, abs=0.01)

    def test_dto_validacao_tipo_operacao_invalido(self):
        with pytest.raises(Exception):
            OperacaoCreateDTO(
                data_operacao=date(2025, 1, 1),
                ativo="WIN",
                tipo_operacao="INVALIDO",
            )
