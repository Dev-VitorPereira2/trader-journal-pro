from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database.base import Base


class Emocao(Base):
    __tablename__ = "emocoes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False, unique=True)

    operacoes = relationship("Operacao", back_populates="emocao")

    def __repr__(self) -> str:
        return f"<Emocao id={self.id} nome={self.nome}>"
