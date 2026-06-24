"""
Testes do serviço de analytics.
"""
import pytest
from datetime import date

from services.analytics_service import AnalyticsService
from models import Operacao


def _add_op(session, data, ativo, resultado, estrategia_id=None, emocao_id=None, hora=None):
    from datetime import time
    op = Operacao(
        data_operacao=data,
        ativo=ativo,
        tipo_operacao="COMPRA",
        resultado_reais=resultado,
        quantidade_contratos=1,
        estrategia_id=estrategia_id,
        emocao_id=emocao_id,
        horario_entrada=time(hora, 0) if hora is not None else None,
        seguiu_plano=resultado >= 0,
    )
    session.add(op)
    session.flush()
    return op


class TestAnalyticsService:
    @pytest.fixture(autouse=True)
    def setup(self, session, estrategia_smc, emocao_confiante, emocao_ansioso):
        self.session = session
        self.est = estrategia_smc
        self.em_conf = emocao_confiante
        self.em_ans = emocao_ansioso

        _add_op(session, date(2025, 1, 2), "WINM25", 500.0, estrategia_smc.id, emocao_confiante.id, hora=9)
        _add_op(session, date(2025, 1, 3), "WINM25", -200.0, estrategia_smc.id, emocao_ansioso.id, hora=14)
        _add_op(session, date(2025, 1, 6), "WDOK25", 300.0, estrategia_smc.id, emocao_confiante.id, hora=10)
        _add_op(session, date(2025, 1, 7), "WDOK25", -100.0, estrategia_smc.id, emocao_ansioso.id, hora=15)
        _add_op(session, date(2025, 1, 8), "PETR4", 150.0, estrategia_smc.id, emocao_confiante.id, hora=9)

    def test_kpis_basicos(self):
        service = AnalyticsService(self.session)
        kpis = service.get_kpis()

        assert kpis["total_operacoes"] == 5
        assert kpis["resultado_liquido"] == pytest.approx(650.0, abs=0.01)
        assert kpis["lucro_total"] == pytest.approx(950.0, abs=0.01)
        assert kpis["prejuizo_total"] == pytest.approx(300.0, abs=0.01)
        assert kpis["taxa_acerto"] == pytest.approx(60.0, abs=0.01)
        assert kpis["melhor_operacao"] == pytest.approx(500.0, abs=0.01)
        assert kpis["pior_operacao"] == pytest.approx(-200.0, abs=0.01)

    def test_profit_factor(self):
        service = AnalyticsService(self.session)
        kpis = service.get_kpis()
        # PF = 950 / 300 ≈ 3.17
        assert kpis["profit_factor"] == pytest.approx(3.17, abs=0.1)

    def test_curva_capital_cresce(self):
        service = AnalyticsService(self.session)
        df = service.get_curva_capital()
        assert not df.empty
        assert "resultado_acumulado" in df.columns
        assert df["resultado_acumulado"].iloc[-1] == pytest.approx(650.0, abs=0.01)

    def test_resultado_diario(self):
        service = AnalyticsService(self.session)
        df = service.get_resultado_diario()
        assert not df.empty
        assert "data" in df.columns
        assert "resultado" in df.columns

    def test_resultado_mensal(self):
        service = AnalyticsService(self.session)
        df = service.get_resultado_mensal()
        assert not df.empty
        assert len(df) == 1  # Tudo em Jan/2025

    def test_resultado_por_estrategia(self):
        service = AnalyticsService(self.session)
        df = service.get_resultado_por_estrategia()
        assert not df.empty
        assert "SMC" in df["estrategia"].values
        smc_row = df[df["estrategia"] == "SMC"].iloc[0]
        assert smc_row["total_ops"] == 5
        assert smc_row["resultado_total"] == pytest.approx(650.0, abs=0.01)

    def test_resultado_por_ativo(self):
        service = AnalyticsService(self.session)
        df = service.get_resultado_por_ativo()
        assert not df.empty
        ativos = df["ativo"].tolist()
        assert "WINM25" in ativos
        assert "WDOK25" in ativos
        assert "PETR4" in ativos

    def test_resultado_por_horario(self):
        service = AnalyticsService(self.session)
        df = service.get_resultado_por_horario()
        assert not df.empty
        horas = df["hora"].tolist()
        assert 9 in horas
        assert 14 in horas

    def test_analise_emocoes(self):
        service = AnalyticsService(self.session)
        df = service.get_analise_emocoes()
        assert not df.empty
        emocoes = df["emocao"].tolist()
        assert "Confiante" in emocoes
        assert "Ansioso" in emocoes

        confiante = df[df["emocao"] == "Confiante"].iloc[0]
        assert confiante["resultado_total"] == pytest.approx(950.0, abs=0.01)
        assert confiante["taxa_acerto"] == pytest.approx(100.0, abs=0.01)

        ansioso = df[df["emocao"] == "Ansioso"].iloc[0]
        assert ansioso["resultado_total"] == pytest.approx(-300.0, abs=0.01)
        assert ansioso["taxa_acerto"] == pytest.approx(0.0, abs=0.01)

    def test_insights_nao_vazio(self):
        service = AnalyticsService(self.session)
        insights = service.get_insights()
        assert isinstance(insights, list)
        assert len(insights) > 0

    def test_distribuicao_resultados(self):
        service = AnalyticsService(self.session)
        df = service.get_distribuicao_resultados()
        assert not df.empty
        assert "resultado_reais" in df.columns

    def test_kpis_sem_operacoes(self, session):
        service = AnalyticsService(session)
        # Sessão nova sem operações
        from sqlalchemy import create_engine
        from sqlalchemy.orm import sessionmaker
        engine = create_engine("sqlite:///:memory:")
        from database.base import Base
        from models import Operacao, Emocao, Estrategia, Upload  # noqa
        Base.metadata.create_all(engine)
        S = sessionmaker(bind=engine)
        s = S()
        service2 = AnalyticsService(s)
        kpis = service2.get_kpis()
        assert kpis["total_operacoes"] == 0
        assert kpis["resultado_liquido"] == 0.0
        s.close()

    def test_max_sequencia_ganhos(self):
        service = AnalyticsService(self.session)
        kpis = service.get_kpis()
        assert kpis["sequencia_ganhos"] >= 1

    def test_resultado_por_dia_semana(self):
        service = AnalyticsService(self.session)
        df = service.get_resultado_por_dia_semana()
        assert not df.empty
        assert "dia_semana" in df.columns
