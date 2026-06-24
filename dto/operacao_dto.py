from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import date, time


class OperacaoCreateDTO(BaseModel):
    data_operacao: date
    ativo: str = Field(..., min_length=1, max_length=20)
    tipo_operacao: str = Field(..., pattern="^(COMPRA|VENDA)$")
    estrategia_id: Optional[int] = None
    emocao_id: Optional[int] = None
    entrada: Optional[float] = None
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    saida: Optional[float] = None
    resultado_reais: Optional[float] = None
    resultado_pontos: Optional[float] = None
    horario_entrada: Optional[time] = None
    horario_saida: Optional[time] = None
    quantidade_contratos: Optional[int] = Field(default=1, ge=1)
    observacoes: Optional[str] = None
    seguiu_plano: Optional[bool] = True
    operou_fora_do_plano: Optional[bool] = False

    @field_validator("ativo")
    @classmethod
    def ativo_upper(cls, v: str) -> str:
        return v.upper().strip()


class OperacaoUpdateDTO(OperacaoCreateDTO):
    id: int


class OperacaoResponseDTO(BaseModel):
    id: int
    data_operacao: date
    ativo: str
    tipo_operacao: str
    estrategia_id: Optional[int] = None
    estrategia_nome: Optional[str] = None
    emocao_id: Optional[int] = None
    emocao_nome: Optional[str] = None
    entrada: Optional[float] = None
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    saida: Optional[float] = None
    resultado_reais: Optional[float] = None
    resultado_pontos: Optional[float] = None
    horario_entrada: Optional[time] = None
    horario_saida: Optional[time] = None
    quantidade_contratos: Optional[int] = None
    observacoes: Optional[str] = None
    seguiu_plano: Optional[bool] = None
    operou_fora_do_plano: Optional[bool] = None

    model_config = {"from_attributes": True}


class OperacaoFilterDTO(BaseModel):
    data_inicio: Optional[date] = None
    data_fim: Optional[date] = None
    ativo: Optional[str] = None
    estrategia_id: Optional[int] = None
    emocao_id: Optional[int] = None
    tipo_resultado: Optional[str] = None  # ganho | perda | neutro
