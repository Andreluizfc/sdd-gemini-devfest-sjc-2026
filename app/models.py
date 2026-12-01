from enum import Enum
from typing import Optional
from sqlmodel import SQLModel, Field
from pydantic import EmailStr, field_validator

class TrilhaEnum(str, Enum):
    """
    Define as trilhas disponíveis no DevFest SJC 2026.
    """
    WEB = "Web"
    MOBILE = "Mobile"
    CLOUD = "Cloud"
    IA = "IA"

class InscricaoBase(SQLModel):
    """
    Classe base contendo apenas os dados da inscrição.
    No SQLModel, classes com 'table=True' pulam a validação do Pydantic.
    Usamos esta classe base (sem table=True) para garantir que as validações funcionem.
    """
    nome: str = Field(index=True)
    email: EmailStr = Field(unique=True, index=True)
    trilha: TrilhaEnum

    @field_validator("email", mode="before")
    @classmethod
    def normalizar_email(cls, v):
        """
        Normaliza o e-mail para letras minúsculas.
        """
        if isinstance(v, str):
            return v.lower()
        return v

class Inscricao(InscricaoBase, table=True):
    """
    Representação da tabela no banco de dados.
    Herda os campos e validações da base e adiciona o ID (chave primária).
    """
    id: Optional[int] = Field(default=None, primary_key=True)

class InscricaoCreate(InscricaoBase):
    """
    Modelo usado para receber dados da API (POST).
    Herda da base para garantir que os dados de entrada sejam validados pelo Pydantic.
    """
    pass
