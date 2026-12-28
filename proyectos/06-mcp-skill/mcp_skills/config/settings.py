import os

from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()


def _variable_requerida(nombre: str) -> str:
    valor = os.getenv(nombre)
    if valor is None or not valor.strip():
        raise ValueError(
            f"Falta la variable de entorno requerida {nombre}. "
            "Configúrala en el archivo .env."
        )
    return valor


class ServerConfig(BaseModel):
    nombre: str
    host: str
    puerto: int
    origen_skills: str

    @classmethod
    def desde_entorno(cls) -> "ServerConfig":
        return cls(
            nombre=_variable_requerida("MCP_SERVER_NAME"),
            host=_variable_requerida("HOST"),
            puerto=_variable_requerida("PORT"),
            origen_skills=_variable_requerida("MCP_SKILLS_DIR"),
        )
