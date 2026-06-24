from sqlalchemy import (
    Column, Integer, String, Float, Boolean, Text,
    Date, Time, ForeignKey, Index,
)
from sqlalchemy.orm import relationship
from database.base import Base, TimestampMixin


class Operacao(Base, TimestampMixin):
    __tablename__ = "operacoes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    data_operacao = Column(Date, nullable=False, index=True)
    ativo = Column(String(20), nullable=False, index=True)
    tipo_operacao = Column(String(10), nullable=False)  # COMPRA | VENDA

    estrategia_id = Column(Integer, ForeignKey("estrategias.id"), nullable=True, index=True)
    emocao_id = Column(Integer, ForeignKey("emocoes.id"), nullable=True, index=True)

    entrada = Column(Float, nullable=True)
    stop_loss = Column(Float, nullable=True)
    take_profit = Column(Float, nullable=True)
    saida = Column(Float, nullable=True)

    resultado_reais = Column(Float, nullable=True)
    resultado_pontos = Column(Float, nullable=True)

    horario_entrada = Column(Time, nullable=True)
    horario_saida = Column(Time, nullable=True)

    quantidade_contratos = Column(Integer, nullable=True, default=1)
    observacoes = Column(Text, nullable=True)

    seguiu_plano = Column(Boolean, nullable=True, default=True)
    operou_fora_do_plano = Column(Boolean, nullable=True, default=False)

    # Relationships
    estrategia = relationship("Estrategia", back_populates="operacoes")
    emocao = relationship("Emocao", back_populates="operacoes")
    uploads = relationship("Upload", back_populates="operacao", cascade="all, delete-orphan")

    __table_args__ = (
        Index("idx_operacao_data_ativo", "data_operacao", "ativo"),
        Index("idx_operacao_resultado", "resultado_reais"),
    )

    def __repr__(self) -> str:
        return f"<Operacao id={self.id} ativo={self.ativo} data={self.data_operacao}>"
