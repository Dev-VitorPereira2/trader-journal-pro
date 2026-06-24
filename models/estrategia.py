from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from database.base import Base


class Estrategia(Base):
    __tablename__ = "estrategias"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(150), nullable=False, unique=True)
    descricao = Column(Text, nullable=True)

    operacoes = relationship("Operacao", back_populates="estrategia")

    def __repr__(self) -> str:
        return f"<Estrategia id={self.id} nome={self.nome}>"
