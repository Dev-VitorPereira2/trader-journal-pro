"""
Script de inicialização do banco de dados.
Cria as tabelas e insere dados padrão (estratégias e emoções).
"""
from database.base import Base
from database.connection import engine, get_db_session
from models import Emocao, Estrategia, Operacao, Upload  # noqa: F401 — garante registro no metadata
from config.logging_config import logger

EMOCOES_DEFAULT = [
    "Confiante",
    "Ansioso",
    "Medo",
    "Eufórico",
    "Neutro",
    "Frustrado",
    "Focado",
    "Impaciente",
]

ESTRATEGIAS_DEFAULT = [

]


def create_tables() -> None:
    logger.info("Criando tabelas no banco de dados...")
    Base.metadata.create_all(bind=engine)
    logger.info("Tabelas criadas com sucesso.")


def seed_data() -> None:
    logger.info("Populando dados padrão...")
    with get_db_session() as session:
        # Emoções
        for nome in EMOCOES_DEFAULT:
            exists = session.query(Emocao).filter(Emocao.nome == nome).first()
            if not exists:
                session.add(Emocao(nome=nome))

        # Estratégias
        for est in ESTRATEGIAS_DEFAULT:
            exists = session.query(Estrategia).filter(Estrategia.nome == est["nome"]).first()
            if not exists:
                session.add(Estrategia(nome=est["nome"], descricao=est["descricao"]))

    logger.info("Seed concluído.")


def init_db() -> None:
    create_tables()
    seed_data()


if __name__ == "__main__":
    init_db()
    print("✅ Banco de dados inicializado com sucesso!")
