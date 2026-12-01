from enum import Enum
from typing import Optional
from sqlmodel import SQLModel, Field
from pydantic import EmailStr, field_validator

class TrilhaEnum(str, Enum):
    """
    Define as trilhas disponíveis no DevFest SJC 2026.
    O uso de Enum garante que apenas valores válidos sejam aceitos pela API.
    """
    WEB = "Web"
    MOBILE = "Mobile"
    CLOUD = "Cloud"
    IA = "IA"

class Inscricao(SQLModel, table=True):
    """
    Representa uma inscrição no evento.
    table=True indica que esta classe mapeia para uma tabela no banco de dados.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # O nome é obrigatório para identificação do participante
    nome: str = Field(index=True)
    
    # O e-mail é único (unique=True) para evitar duplicidade de inscrições
    # EmailStr valida o formato do e-mail automaticamente
    email: EmailStr = Field(unique=True, index=True)
    
    # A trilha de interesse do participante
    trilha: TrilhaEnum

    @field_validator("email", mode="before")
    @classmethod
    def normalizar_email(cls, v):
        """
        Normaliza o e-mail para letras minúsculas antes da validação.
        Isso evita que 'User@Exemplo.com' e 'user@exemplo.com' sejam tratados como diferentes.
        """
        if isinstance(v, str):
            return v.lower()
        return v
