from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database.base import Base, TimestampMixin


class Upload(Base, TimestampMixin):
    __tablename__ = "uploads"

    id = Column(Integer, primary_key=True, autoincrement=True)
    operacao_id = Column(Integer, ForeignKey("operacoes.id", ondelete="CASCADE"), nullable=False, index=True)
    tipo_imagem = Column(String(50), nullable=True)  # entrada, saida, setup, outro
    caminho_arquivo = Column(String(500), nullable=False)

    operacao = relationship("Operacao", back_populates="uploads")

    def __repr__(self) -> str:
        return f"<Upload id={self.id} operacao_id={self.operacao_id}>"
