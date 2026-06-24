from pydantic import BaseModel, Field
from typing import Optional


class EstrategiaCreateDTO(BaseModel):
    nome: str = Field(..., min_length=1, max_length=150)
    descricao: Optional[str] = None


class EstrategiaResponseDTO(BaseModel):
    id: int
    nome: str
    descricao: Optional[str] = None

    model_config = {"from_attributes": True}
