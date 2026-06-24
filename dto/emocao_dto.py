from pydantic import BaseModel, Field


class EmocaoCreateDTO(BaseModel):
    nome: str = Field(..., min_length=1, max_length=100)


class EmocaoResponseDTO(BaseModel):
    id: int
    nome: str

    model_config = {"from_attributes": True}
