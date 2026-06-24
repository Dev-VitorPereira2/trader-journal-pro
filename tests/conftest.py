"""
Fixtures globais do pytest.
Usa SQLite in-memory para não depender de MySQL nos testes.
"""
import pytest
from datetime import date
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from database.base import Base
from models import Emocao, Estrategia, Operacao, Upload  # noqa: F401


TEST_DATABASE_URL = "sqlite:///:memory:"


@pytest.fixture(scope="session")
def engine():
    eng = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=eng)
    yield eng
    Base.metadata.drop_all(bind=eng)


@pytest.fixture(scope="function")
def session(engine) -> Session:
    connection = engine.connect()
    transaction = connection.begin()
    TestSession = sessionmaker(bind=connection)
    sess = TestSession()
    yield sess
    sess.close()
    transaction.rollback()
    connection.close()


@pytest.fixture
def emocao_confiante(session) -> Emocao:
    em = Emocao(nome="Confiante")
    session.add(em)
    session.flush()
    return em


@pytest.fixture
def emocao_ansioso(session) -> Emocao:
    em = Emocao(nome="Ansioso")
    session.add(em)
    session.flush()
    return em


@pytest.fixture
def estrategia_smc(session) -> Estrategia:
    est = Estrategia(nome="SMC", descricao="Smart Money Concepts")
    session.add(est)
    session.flush()
    return est


@pytest.fixture
def operacao_ganho(session, estrategia_smc, emocao_confiante) -> Operacao:
    op = Operacao(
        data_operacao=date(2025, 1, 15),
        ativo="WINM25",
        tipo_operacao="COMPRA",
        estrategia_id=estrategia_smc.id,
        emocao_id=emocao_confiante.id,
        entrada=129500.0,
        stop_loss=129200.0,
        take_profit=130000.0,
        saida=130000.0,
        resultado_reais=500.0,
        resultado_pontos=500.0,
        quantidade_contratos=1,
        seguiu_plano=True,
        operou_fora_do_plano=False,
    )
    session.add(op)
    session.flush()
    return op


@pytest.fixture
def operacao_perda(session, estrategia_smc, emocao_ansioso) -> Operacao:
    op = Operacao(
        data_operacao=date(2025, 1, 16),
        ativo="WINM25",
        tipo_operacao="VENDA",
        estrategia_id=estrategia_smc.id,
        emocao_id=emocao_ansioso.id,
        entrada=130000.0,
        stop_loss=130300.0,
        saida=130300.0,
        resultado_reais=-300.0,
        resultado_pontos=-300.0,
        quantidade_contratos=1,
        seguiu_plano=False,
        operou_fora_do_plano=True,
    )
    session.add(op)
    session.flush()
    return op
